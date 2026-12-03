#!/usr/bin/env python3
"""Controlla i passi della giornata e registra un solo rilancio per fase."""
import argparse
import datetime as dt
import json
import pathlib
import subprocess
import sys

ATTIVI = {"queued", "in_progress", "pending", "waiting", "requested"}
FLUSSI = ("dopo-giornata.yml", "radio-giornata.yml", "video-giornata.yml")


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


def scegli_passo(dati, giornate, tentativi, attivi, radio_ok, video_ok, ora=None):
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
        if eta is not None and eta > 180 and f"{n}:{fase}" not in tentativi and flusso not in attivi:
            return {"giornata": n, "fase": fase, "flusso": flusso, "input": []}
        return None

    if not radio_ok and eta is not None and eta > 30:
        fase = "radio"
        flusso = "radio-giornata.yml"
        if f"{n}:{fase}" not in tentativi and flusso not in attivi:
            return {"giornata": n, "fase": fase, "flusso": flusso, "input": ["-f", "subito=1"]}

    if not video_ok and eta is not None and eta > 40:
        fase = "video"
        flusso = "video-giornata.yml"
        if f"{n}:{fase}" not in tentativi and flusso not in attivi:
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
            or f"gh workflow run è uscito con {risultato.returncode}"
        )
    return risultato.stdout


def flussi_attivi():
    attivi = set()
    for flusso in FLUSSI:
        testo = gh(
            "run", "list", "--workflow", flusso, "--limit", "20",
            "--json", "status",
        )
        try:
            runs = json.loads(testo or "[]")
        except json.JSONDecodeError as errore:
            raise RuntimeError(f"Risposta JSON non valida per {flusso}: {errore}") from errore
        if any(run_attivo(run) for run in runs):
            attivi.add(flusso)
    return attivi


def salva_tentativo(code, tentativi, passo):
    chiave = f"{passo['giornata']}:{passo['fase']}"
    if chiave in tentativi:
        return False
    tentativi[chiave] = dt.datetime.now(dt.timezone.utc).isoformat()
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
    esegui("commit", "-m", f"Custode: registra un tentativo {passo['fase']} della {passo['giornata']}")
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
    attivi = flussi_attivi()
    passo = scegli_passo(dati, giornate, tentativi, attivi, radio_ok, video_ok)
    if passo is None:
        print("Custode: nessun passo da rilanciare")
        return 0

    if not salva_tentativo(code, tentativi, passo):
        print(f"Custode: tentativo {passo['fase']} della giornata {passo['giornata']} già registrato")
        return 0

    comando = ["workflow", "run", passo["flusso"], "--ref", "main", *passo["input"]]
    try:
        controlla_dispatch(comando)
    except RuntimeError as errore:
        print(f"Custode: il marker è stato salvato ma il rilancio è fallito: {errore}", file=sys.stderr)
        return 1
    print(f"Custode: rilancio inviato per {passo['fase']} della giornata {passo['giornata']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
