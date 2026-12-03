#!/usr/bin/env python3
"""Prove automatiche delle decisioni e dell'idempotenza del Custode."""
import datetime as dt
import json
import pathlib
import sys
import tempfile
import unittest
from unittest.mock import patch
from types import SimpleNamespace

import custode
from custode import allarmi, controlla_dispatch, run_attivo, run_falliti, scegli_passo


ORA = dt.datetime(2026, 12, 3, 12, 0, tzinfo=dt.timezone.utc)


def dati_giornata(minuti=200, chiusa=True):
    giocata = [[None, None, None, None, "1"]] if chiusa else [[None, None, None, None, "-"]]
    return {
        "cal": {"lega": [{"n": 9, "sa": "serie", "m": giocata}]},
        "calcTs": {"serie": (ORA - dt.timedelta(minutes=minuti)).isoformat()},
        "votiTs": {},
    }


class ProveCustode(unittest.TestCase):
    def test_nessuna_giornata_chiusa(self):
        self.assertIsNone(scegli_passo(dati_giornata(chiusa=False), {}, {}, set(), False, False, ORA))

    def test_giornata_calcolata_con_radio_e_video_presenti(self):
        giornate = {"9": {"fatta": True}}
        self.assertIsNone(scegli_passo(dati_giornata(), giornate, {}, set(), True, True, ORA))

    def test_calcoli_mancanti_dopo_soglia(self):
        passo = scegli_passo(dati_giornata(), {}, {}, set(), False, False, ORA)
        self.assertEqual((passo["fase"], passo["flusso"]), ("calcoli", "dopo-giornata.yml"))

    def test_radio_gia_uscita(self):
        giornate = {"9": {"fatta": True}}
        self.assertIsNone(scegli_passo(dati_giornata(), giornate, {}, set(), True, True, ORA))

    def test_radio_mancante_viene_rilanciata(self):
        giornate = {"9": {"fatta": True}}
        passo = scegli_passo(dati_giornata(), giornate, {}, set(), False, True, ORA)
        self.assertEqual((passo["fase"], passo["flusso"]), ("radio", "radio-giornata.yml"))

    def test_video_mancante_viene_rilanciato(self):
        giornate = {"9": {"fatta": True}}
        passo = scegli_passo(dati_giornata(), giornate, {}, set(), True, False, ORA)
        self.assertEqual((passo["fase"], passo["flusso"]), ("video", "video-giornata.yml"))

    def test_run_attivo_blocca_il_rilancio(self):
        run = {"status": "in_progress"}
        self.assertTrue(run_attivo(run))
        passo = scegli_passo(
            dati_giornata(), {"9": {"fatta": True}}, {}, {"radio-giornata.yml"},
            False, True, ORA,
        )
        self.assertIsNone(passo)

    def test_marker_recente_senza_esito_blocca(self):
        run = {"status": "completed", "conclusion": "failure"}
        self.assertFalse(run_attivo(run))
        tentativi = {"9:radio": "2026-12-03T11:00:00+00:00"}
        self.assertIsNone(scegli_passo(
            dati_giornata(), {"9": {"fatta": True}}, tentativi, set(),
            False, True, ORA,
        ))

    def test_marker_scade(self):
        tentativi = {"9:radio": ["2026-12-03T05:00:00+00:00"]}
        passo = scegli_passo(dati_giornata(500), {"9": {"fatta": True}}, tentativi, set(), False, True, ORA)
        self.assertEqual(passo["fase"], "radio")

    def test_run_avviato_fallito_riprova_e_segnala(self):
        giornate = {"9": {"fatta": True}}
        tentativi = {"9:radio": ["2026-12-03T11:00:00+00:00"], "9:radio:run": 501}
        runs = {"radio-giornata.yml": [{"id": 501, "status": "completed", "conclusion": "failure",
                                        "event": "workflow_dispatch", "createdAt": "2026-12-03T11:00:05Z"}]}
        falliti = run_falliti(tentativi, 9, runs)
        self.assertEqual(falliti, {"radio-giornata.yml"})
        passo = scegli_passo(dati_giornata(), giornate, tentativi, set(), False, True, ORA, falliti)
        self.assertEqual(passo["fase"], "radio")
        self.assertTrue(allarmi(dati_giornata(), giornate, tentativi, falliti, False, True, ORA))

    def test_run_vecchio_o_di_orario_non_conta(self):
        tentativi = {"9:radio": ["2026-12-03T11:00:00+00:00"], "9:radio:run": 501}
        runs = {"radio-giornata.yml": [
            {"id": 400, "conclusion": "failure", "event": "workflow_dispatch", "createdAt": "2026-12-03T09:00:00Z"},
            {"id": 502, "conclusion": "failure", "event": "schedule", "createdAt": "2026-12-03T11:20:00Z"},
            {"id": 501, "status": "in_progress", "conclusion": None, "event": "workflow_dispatch"},
        ]}
        self.assertEqual(run_falliti(tentativi, 9, runs), set())

    def test_altro_dispatch_bot_non_correlato_non_conta(self):
        """Un altro workflow lancia la Radio con lo stesso token (github-actions[bot]) e fallisce: non è il run del Custode."""
        tentativi = {"9:radio": ["2026-12-03T11:00:00+00:00"], "9:radio:run": 501}
        runs = {"radio-giornata.yml": [
            {"id": 503, "conclusion": "failure", "event": "workflow_dispatch", "createdAt": "2026-12-03T11:00:30Z"},
            {"id": 501, "conclusion": "success", "event": "workflow_dispatch", "createdAt": "2026-12-03T11:00:05Z"},
        ]}
        self.assertEqual(run_falliti(tentativi, 9, runs), set())

    def test_senza_identificativo_decide_la_scadenza(self):
        tentativi = {"9:radio": ["2026-12-03T11:00:00+00:00"]}
        runs = {"radio-giornata.yml": [{"id": 501, "conclusion": "failure", "event": "workflow_dispatch"}]}
        self.assertEqual(run_falliti(tentativi, 9, runs), set())

    def test_invio_rest_con_input_e_identificativo(self):
        risultato = SimpleNamespace(returncode=0, stdout='{"workflow_run_id": 777}', stderr="")
        with patch.dict("os.environ", {"GH_REPO": "o/r"}), patch("custode.subprocess.run", return_value=risultato) as run:
            self.assertEqual(custode.invia({"flusso": "radio-giornata.yml", "input": ["-f", "subito=1"]}), 777)
        comando = run.call_args[0][0]
        self.assertIn("repos/o/r/actions/workflows/radio-giornata.yml/dispatches", comando)
        self.assertIn("inputs[subito]=1", comando)
        self.assertIn("return_run_details=true", comando)

    def test_run_manuale_fallito_non_e_del_custode(self):
        giornate = {"9": {"fatta": True}}
        tentativi = {"9:radio": ["2026-12-03T11:00:00+00:00"]}
        tentativi["9:radio:run"] = 501
        runs = {"radio-giornata.yml": [{"id": 900, "status": "completed", "conclusion": "failure", "event": "workflow_dispatch",
                                        "createdAt": "2026-12-03T11:10:00Z"}]}
        falliti = run_falliti(tentativi, 9, runs)
        self.assertEqual(falliti, set())
        self.assertIsNone(scegli_passo(dati_giornata(), giornate, tentativi, set(), False, True, ORA, falliti))
        self.assertEqual(allarmi(dati_giornata(), giornate, tentativi, falliti, False, True, ORA), [])

    def test_tentativi_esauriti_solo_allarme(self):
        giornate = {"9": {"fatta": True}}
        tentativi = {"9:radio": ["2026-12-03T03:00:00+00:00", "2026-12-03T04:00:00+00:00"]}
        self.assertIsNone(scegli_passo(dati_giornata(600), giornate, tentativi, set(), False, True, ORA))
        self.assertTrue(allarmi(dati_giornata(600), giornate, tentativi, set(), False, True, ORA))
        self.assertEqual(allarmi(dati_giornata(600), giornate, tentativi, set(), True, True, ORA), [])

    def test_seconda_esecuzione_identica_non_rilancia(self):
        giornate = {"9": {"fatta": True}}
        tentativi = {}
        primo = scegli_passo(dati_giornata(), giornate, tentativi, set(), False, True, ORA)
        tentativi[f"{primo['giornata']}:{primo['fase']}"] = "2026-12-03T11:00:00+00:00"
        secondo = scegli_passo(dati_giornata(), giornate, tentativi, set(), False, True, ORA)
        self.assertIsNotNone(primo)
        self.assertIsNone(secondo)

    def test_dispatch_controlla_esito_gh(self):
        risultato = SimpleNamespace(returncode=1, stdout="", stderr="API error")
        with patch("custode.subprocess.run", return_value=risultato):
            with self.assertRaisesRegex(RuntimeError, "API error"):
                controlla_dispatch(["workflow", "run", "radio-giornata.yml"])



class ScenarioFallimentoDownstream(unittest.TestCase):
    """Dispatch accettato, run del destinatario fallito, giri successivi del Custode (gh e git finti)."""

    def giro(self, code, site, runs, invii):
        def dispatch(passo):
            invii.append(passo["flusso"])
            run_id = 600 + len(invii)
            runs.setdefault(passo["flusso"], []).append({"id": run_id, "status": "completed", "conclusion": "failure",
                                                         "event": "workflow_dispatch",
                                                         "createdAt": dt.datetime.now(dt.timezone.utc).isoformat()})
            return run_id

        def salva(code_, tentativi, passo, run_id=None):
            chiave = f"{passo['giornata']}:{passo['fase']}"
            if run_id is None:
                tentativi[chiave] = custode.invii(tentativi, chiave) + [dt.datetime.now(dt.timezone.utc).isoformat()]
                tentativi.pop(f"{chiave}:run", None)
            else:
                tentativi[f"{chiave}:run"] = run_id
            (code_ / "calcoli" / "custode-tentativi.json").write_text(json.dumps(tentativi), encoding="utf-8")

        argv = ["custode.py", "--code", str(code), "--site", str(site)]
        with patch.object(sys, "argv", argv), patch("custode.leggi_runs", return_value=runs), \
                patch("custode.invia", side_effect=dispatch), \
                patch("custode.salva_tentativo", side_effect=salva):
            return custode.main()

    def test_recupero_e_allarme(self):
        with tempfile.TemporaryDirectory() as tmp:
            code, site = pathlib.Path(tmp, "code"), pathlib.Path(tmp, "site")
            (code / "calcoli").mkdir(parents=True)
            site.mkdir()
            dati = dati_giornata()
            dati["calcTs"]["serie"] = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=200)).isoformat()
            (site / "data.json").write_text(json.dumps(dati), encoding="utf-8")
            (code / "calcoli" / "giornate.json").write_text('{"9": {"fatta": true}}', encoding="utf-8")
            (site / "girrr" / "video").mkdir(parents=True)
            (site / "girrr" / "video" / "g09.mp4").write_text("", encoding="utf-8")
            runs, invii = {}, []
            self.assertEqual(self.giro(code, site, runs, invii), 0)  # primo invio, nessun esito ancora
            self.assertEqual(self.giro(code, site, runs, invii), 1)  # run fallito: riprova e segnala
            self.assertEqual(self.giro(code, site, runs, invii), 1)  # di nuovo fallito: solo allarme
            self.assertEqual(self.giro(code, site, runs, invii), 1)  # niente terzo invio, allarme resta
            self.assertEqual(invii, ["radio-giornata.yml", "radio-giornata.yml"])

    def test_run_manuale_fallito_non_fa_riprovare(self):
        """Dopo l'invio del Custode qualcuno lancia a mano la Radio e fallisce: niente secondo invio, niente allarme."""
        with tempfile.TemporaryDirectory() as tmp:
            code, site = pathlib.Path(tmp, "code"), pathlib.Path(tmp, "site")
            (code / "calcoli").mkdir(parents=True)
            (site / "girrr" / "video").mkdir(parents=True)
            dati = dati_giornata()
            dati["calcTs"]["serie"] = (dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=200)).isoformat()
            (site / "data.json").write_text(json.dumps(dati), encoding="utf-8")
            (code / "calcoli" / "giornate.json").write_text('{"9": {"fatta": true}}', encoding="utf-8")
            (site / "girrr" / "video" / "g09.mp4").write_text("", encoding="utf-8")
            runs, invii = {}, []
            self.assertEqual(self.giro(code, site, runs, invii), 0)
            runs["radio-giornata.yml"] = [{"id": 999, "status": "completed", "conclusion": "failure", "event": "workflow_dispatch",
                                           "createdAt": (dt.datetime.now(dt.timezone.utc) + dt.timedelta(seconds=5)).isoformat()}]
            self.assertEqual(self.giro(code, site, runs, invii), 0)
            self.assertEqual(invii, ["radio-giornata.yml"])


if __name__ == "__main__":
    unittest.main()
