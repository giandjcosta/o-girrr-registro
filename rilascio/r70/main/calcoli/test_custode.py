#!/usr/bin/env python3
"""Prove automatiche delle decisioni e dell'idempotenza del Custode."""
import datetime as dt
import unittest
from unittest.mock import patch
from types import SimpleNamespace

from custode import controlla_dispatch, run_attivo, scegli_passo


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

    def test_run_fallito_non_cancella_il_marker(self):
        run = {"status": "completed", "conclusion": "failure"}
        self.assertFalse(run_attivo(run))
        tentativi = {"9:radio": "2026-12-03T11:00:00+00:00"}
        self.assertIsNone(scegli_passo(
            dati_giornata(), {"9": {"fatta": True}}, tentativi, set(),
            False, True, ORA,
        ))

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


if __name__ == "__main__":
    unittest.main()
