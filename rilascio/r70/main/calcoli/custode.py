#!/usr/bin/env python3
"""Controlla i passi della giornata e li rilancia, con un marker per fase che scade.

Il marker (giornata:fase -> elenco degli invii) evita i doppioni mentre il workflow lavora, ma non blocca
per sempre: scade dopo SCADENZA, o subito se il run avviato è fallito. Al massimo MAX_TENTATIVI invii per
fase; un run fallito o i tentativi esauriti con la fase ancora da fare fanno fallire il job (allarme).
La fase è «fatta» solo dall'esito positivo vero: calcoli in giornate.json, Radio e Video su gh-pages.
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys

ATTIVI = {"queued", "in_progress", "pending", "waiting", "requested"}
FLUSSI = ("dopo-giornata.yml", "radio-giornata.yml", "video-giornata.yml")
FASI = {"calcoli": "dopo-giornata.yml", "radio": "radio-giornata.yml", "video": "video-giornata.yml"}
FALLITI = {"failure", "cancelled", "timed_out", "startup_failure"}
SCADENZA = dt.timedelta(hours=6)  # più del run più lungo (Radio con Gemini)
MAX_TENTATIVI = 2


def leggi_json(percorso, predefinito=None):
    try:
        with percorso.open(encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        if predefinito is not None:
            return predefinito
        raise


def ultima_giornata_chiusa(dati):
    lega = dati.get("cal", {}).get("lega", [])
    chiuse = [
        riga for riga in lega
        if riga.get("m") and all(partita[4] and partita[4] != "-" for partita in riga["m"])
    ]
    return max(chiuse, key=lambda riga: riga["n"]) if chiuse else None


def minuti_dal_calcolo(dati, sa, ora):
    marcature = [
        valore for valore in (
            dati.get("calcTs", {}).get(sa),
            dati.get("votiTs", {}).get(sa),
        )
        if valore
    ]
    if not marcature:
        return None
    istanti = [dt.datetime.fromisoformat(valore.replace("Z", "+00:00")) for valore in marcature]
    return (ora - max(istanti)).total_seconds() / 60


def run_attivo(run):
    return run.get("status") in ATTIVI


def radio_presente(site, giornata, giornate):
    if giornate.get(str(giornata), {}).get("radio"):
        return True
    cartella = site / "girrr" / "voci"
    if not cartella.is_dir():
        return False
    return any(
        f"g{giornata:02d}" in nome.lower()
        or f"giornata-{giornata}" in nome.lower()
        or f"puntata-g{giornata:02d}" in nome.lower()
        for nome in (percorso.name for percorso in cartella.iterdir())
    )


def video_presente(site, giornata):
    cartella = site / "girrr" / "video"
    if not cartella.is_dir():
        return False
    return any(
        f"g{giornata:02d}" in nome.lower()
        or f"-{giornata}." in nome
        or f"giornata{giornata}" in nome.lower()
        for nome in (percorso.name for percorso in cartella.iterdir())
    )


def invii(tentativi, chiave):
    valore = tentativi.get(chiave) or []
    return [valore] if isinstance(valore, str) else list(valore)  # marker vecchio: una data sola


def istante(testo):
    return dt.datetime.fromisoformat(testo.replace("Z", "+00:00"))


def puo_rilanciare(tentativi, chiave, flusso, falliti, ora):
    lista = invii(tentativi, chiave)
    if not lista:
        return True
    if len(lista) >= MAX_TENTATIVI:
        return False
    return flusso in falliti or ora - istante(lista[-1]) > SCADENZA


def run_falliti(tentativi, giornata, runs):
    """Flussi il cui run lanciato dal Custode con l'ultimo invio è finito male.

    Conta solo il run con l'identificativo che GitHub ha restituito all'invio (salvato in "<giornata>:<fase>:run"):
    un altro run dello stesso flusso, lanciato a mano o da un altro workflow, anche se fallisce, non è un tentativo
    del Custode. Senza identificativo (invio non accettato) non c'è nessun run da controllare: decide la scadenza.
    """
    falliti = set()
    for fase, flusso in FASI.items():
        chiave = f"{giornata}:{fase}"
        if not invii(tentativi, chiave) or not tentativi.get(f"{chiave}:run"):
            continue
        if any(run.get("id") == tentativi[f"{chiave}:run"] and run.get("conclusion") in FALLITI
               for run in runs.get(flusso, [])):
            falliti.add(flusso)
    return falliti


def allarmi(dati, giornate, tentativi, falliti, radio_ok, video_ok, ora=None):
    """Messaggi da segnalare: run avviato fallito, o tentativi finiti con la fase ancora da fare."""
    ora = ora or dt.datetime.now(dt.timezone.utc)
    ultima = ultima_giornata_chiusa(dati)
    if ultima is None:
        return []
    n = ultima["n"]
    fatte = {"calcoli": bool(giornate.get(str(n), {}).get("fatta")), "radio": radio_ok, "video": video_ok}
    messaggi = []
    for fase, flusso in FASI.items():
        lista = invii(tentativi, f"{n}:{fase}")
        if fatte[fase] or not lista:
            continue
        if flusso in falliti:
            messaggi.append(f"{fase} della giornata {n}: il run di {flusso} avviato dal Custode è fallito")
        if len(lista) >= MAX_TENTATIVI and (flusso in falliti or ora - istante(lista[-1]) > SCADENZA):
            messaggi.append(f"{fase} della giornata {n}: {len(lista)} tentativi esauriti, serve un controllo a mano")
    return messaggi


def scegli_passo(dati, giornate, tentativi, attivi, radio_ok, video_ok, ora=None, falliti=frozenset()):
    ora = ora or dt.datetime.now(dt.timezone.utc)
    ultima = ultima_giornata_chiusa(dati)
    if ultima is None:
        return None

    n = ultima["n"]
    chiave = str(n)
    sa = str(ultima.get("sa", ""))
    eta = minuti_dal_calcolo(dati, sa, ora)
    fatta = bool(giornate.get(chiave, {}).get("fatta"))

    if not fatta:
        fase = "calcoli"
        flusso = "dopo-giornata.yml"
        if eta is not None and eta > 180 and flusso not in attivi and puo_rilanciare(tentativi, f"{n}:{fase}", flusso, falliti, ora):
            return {"giornata": n, "fase": fase, "flusso": flusso, "input": []}
        return None

    if not radio_ok and eta is not None and eta > 30:
        fase = "radio"
        flusso = "radio-giornata.yml"
        if flusso not in attivi and puo_rilanciare(tentativi, f"{n}:{fase}", flusso, falliti, ora):
            return {"giornata": n, "fase": fase, "flusso": flusso, "input": ["-f", "subito=1"]}

    if not video_ok and eta is not None and eta > 40:
        fase = "video"
        flusso = "video-giornata.yml"
        if flusso not in attivi and puo_rilanciare(tentativi, f"{n}:{fase}", flusso, falliti, ora):
            return {
                "giornata": n,
                "fase": fase,
                "flusso": flusso,
                "input": ["-f", f"giornata={n}"],
            }
    return None


def gh(*argomenti):
    risultato = subprocess.run(["gh", *argomenti], capture_output=True, text=True)
    if risultato.returncode:
        raise RuntimeError(risultato.stderr.strip() or f"gh {argomenti[0]} è uscito con {risultato.returncode}")
    return risultato.stdout


def controlla_dispatch(argomenti):
    risultato = subprocess.run(
        ["gh", *argomenti],
        capture_output=True,
        text=True,
    )
    if risultato.returncode:
        raise RuntimeError(
            risultato.stderr.strip()
            or f"gh {argomenti[0]} è uscito con {risultato.returncode}"
        )
    return risultato.stdout


def invia(passo):
    """Lancia il flusso con l'API REST e restituisce l'identificativo del run creato (return_run_details)."""
    repo = os.environ.get("GH_REPO") or os.environ["REPO"]
    campi = [c if c == "-f" else f"inputs[{c.replace('=', ']=', 1)}" for c in passo["input"]]  # subito=1 → inputs[subito]=1
    testo = controlla_dispatch(["api", "-X", "POST", f"repos/{repo}/actions/workflows/{passo['flusso']}/dispatches",
                                "-f", "ref=main", "-F", "return_run_details=true", *campi])
    try:
        return json.loads(testo or "{}").get("workflow_run_id")
    except json.JSONDecodeError:
        return None


def leggi_runs():
    """Ultimi run di ogni flusso, con identificativo, stato, esito, evento e data."""
    runs = {}
    for flusso in FLUSSI:
        repo = os.environ.get("GH_REPO") or os.environ["REPO"]  # il job parte fuori da una copia git
        testo = gh("api", f"repos/{repo}/actions/workflows/{flusso}/runs?per_page=20")
        try:
            lista = json.loads(testo or "{}").get("workflow_runs", [])
        except json.JSONDecodeError as errore:
            raise RuntimeError(f"Risposta JSON non valida per {flusso}: {errore}") from errore
        runs[flusso] = [
            {
                "id": run.get("id"), "status": run.get("status"), "conclusion": run.get("conclusion"), "event": run.get("event"),
                "createdAt": run.get("created_at"),
            }
            for run in lista
        ]
    return runs


def salva_tentativo(code, tentativi, passo, run_id=None):
    """Prima dell'invio aggiunge l'ora al marker (e toglie l'identificativo del run precedente); dopo, con run_id, salva il nuovo."""
    chiave = f"{passo['giornata']}:{passo['fase']}"
    if run_id is None:
        tentativi[chiave] = invii(tentativi, chiave) + [dt.datetime.now(dt.timezone.utc).isoformat()]
        tentativi.pop(f"{chiave}:run", None)
    else:
        tentativi[f"{chiave}:run"] = run_id
    percorso = code / "calcoli" / "custode-tentativi.json"
    percorso.parent.mkdir(parents=True, exist_ok=True)
    temporaneo = percorso.with_suffix(".json.tmp")
    temporaneo.write_text(json.dumps(tentativi, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    temporaneo.replace(percorso)

    def esegui(*argomenti):
        risultato = subprocess.run(
            ["git", "-C", str(code), *argomenti],
            capture_output=True,
            text=True,
        )
        if risultato.returncode:
            raise RuntimeError(risultato.stderr.strip() or f"git {argomenti[0]} non riuscito")

    esegui("config", "user.name", "github-actions[bot]")
    esegui("config", "user.email", "41898282+github-actions[bot]@users.noreply.github.com")
    esegui("add", "calcoli/custode-tentativi.json")
    esegui("commit", "-m", f"Custode: registra {'il run' if run_id else 'un tentativo'} {passo['fase']} della {passo['giornata']}")
    esegui("pull", "--rebase", "origin", "main")
    esegui("push", "origin", "main")
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--code", required=True, type=pathlib.Path)
    parser.add_argument("--site", required=True, type=pathlib.Path)
    argomenti = parser.parse_args()
    code = argomenti.code.resolve()
    site = argomenti.site.resolve()

    dati = leggi_json(site / "data.json")
    giornate = leggi_json(code / "calcoli" / "giornate.json", {})
    tentativi = leggi_json(code / "calcoli" / "custode-tentativi.json", {})
    ultima = ultima_giornata_chiusa(dati)
    if ultima is None:
        print("Custode: nessuna giornata chiusa")
        return 0

    radio_ok = radio_presente(site, ultima["n"], giornate)
    video_ok = video_presente(site, ultima["n"])
    runs = leggi_runs()
    attivi = {flusso for flusso, lista in runs.items() if any(run_attivo(run) for run in lista)}
    falliti = run_falliti(tentativi, ultima["n"], runs)
    messaggi = allarmi(dati, giornate, tentativi, falliti, radio_ok, video_ok)
    passo = scegli_passo(dati, giornate, tentativi, attivi, radio_ok, video_ok, falliti=falliti)
    if passo is None:
        print("Custode: nessun passo da rilanciare")
    else:
        salva_tentativo(code, tentativi, passo)
        try:
            run_id = invia(passo)
            if run_id:
                salva_tentativo(code, tentativi, passo, run_id)
            print(f"Custode: rilancio inviato per {passo['fase']} della giornata {passo['giornata']}")
        except RuntimeError as errore:
            messaggi.append(f"invio di {passo['flusso']} non riuscito ({errore}); il marker scade da solo")
    for messaggio in messaggi:
        print(f"::error title=Custode::{messaggio}", file=sys.stderr)
    return 1 if messaggi else 0


if __name__ == "__main__":
    raise SystemExit(main())
