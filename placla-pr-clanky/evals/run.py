#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Runner testovacích zadání skillu placla-pr-clanky.

Každé zadání z evals.json spustí přes Claude Code CLI (`claude -p`) s pokynem
řídit se skillem, odpověď uloží a nechá ohodnotit druhým voláním Claude proti
očekáváním (pole "expectations"). Výsledky ukládá do evals/vysledky/<čas>/.

Použití (z kořene skillu, vyžaduje nainstalované Claude Code CLI):
  python3 evals/run.py                 # všechna zadání
  python3 evals/run.py --jen 3 5       # jen vybraná id
  python3 evals/run.py --bez-hodnoceni # jen odpovědi, bez známkování
  python3 evals/run.py --model claude-sonnet-5

Návratový kód: 0 = všechna očekávání splněna, 1 = něco nesplněno, 2 = chyba.
Hodnocení dělá jazykový model, takže není stoprocentně deterministické;
deterministické kontroly článků dělá scripts/kontrola_clanku.py.
"""

import argparse
import datetime
import json
import pathlib
import re
import subprocess
import sys

ADRESAR = pathlib.Path(__file__).resolve().parent
KOREN_SKILLU = ADRESAR.parent
NASTROJE = "Read,Glob,Grep,Bash(python3:*)"


def zavolej_claude(prompt, model=None, nastroje=None):
    prikaz = ["claude", "-p", prompt]
    if model:
        prikaz += ["--model", model]
    if nastroje:
        prikaz += ["--allowedTools", nastroje]
    hotovo = subprocess.run(prikaz, capture_output=True, text=True, timeout=1200)
    if hotovo.returncode != 0:
        raise RuntimeError(f"claude skončil kódem {hotovo.returncode}: {hotovo.stderr.strip()[:500]}")
    return hotovo.stdout.strip()


def vyrez_json(text):
    """Z odpovědi hodnotitele vyřízne první JSON objekt (i z bloku ```json)."""
    m = re.search(r"\{.*\}", text, re.DOTALL)
    if not m:
        raise ValueError("v odpovědi hodnotitele není JSON")
    return json.loads(m.group(0))


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--jen", nargs="*", type=int, help="spustit jen zadání s těmito id")
    ap.add_argument("--model", help="model pro obě volání (jinak výchozí model CLI)")
    ap.add_argument("--nastroje", default=NASTROJE, help="hodnota --allowedTools pro běh zadání")
    ap.add_argument("--bez-hodnoceni", action="store_true", help="jen vygenerovat odpovědi")
    arg = ap.parse_args()

    evals = json.loads((ADRESAR / "evals.json").read_text(encoding="utf-8"))["evals"]
    if arg.jen:
        evals = [e for e in evals if e["id"] in arg.jen]
    if not evals:
        print("Žádná zadání k běhu.", file=sys.stderr)
        return 2

    slozka = ADRESAR / "vysledky" / datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    celkem = splneno = 0
    selhala_zadani = []

    for e in evals:
        cil = slozka / f"eval-{e['id']}"
        cil.mkdir(parents=True)
        soubory = "\n".join(f"- {KOREN_SKILLU / s}" for s in e.get("files", []))
        prompt = (
            f"Přečti si skill v adresáři {KOREN_SKILLU} (soubor SKILL.md; referenční soubory"
            f" a skripty používej tak, jak SKILL.md říká) a přesně podle něj vyřiď toto zadání"
            f" uživatele. Nemáš k dispozici konektor PlaCla ani proměnnou PLACLA_API_KEY,"
            f" pracuješ v režimu bez API. Odpověz tak, jak bys odpověděl uživateli.\n\n"
            f"Zadání uživatele:\n{e['prompt']}\n"
            + (f"\nSoubory přiložené uživatelem:\n{soubory}\n" if soubory else "")
        )
        print(f"[eval-{e['id']}] spouštím…", flush=True)
        try:
            odpoved = zavolej_claude(prompt, arg.model, arg.nastroje)
        except Exception as chyba:
            print(f"[eval-{e['id']}] CHYBA běhu: {chyba}", file=sys.stderr)
            selhala_zadani.append(e["id"])
            continue
        (cil / "odpoved.md").write_text(odpoved, encoding="utf-8")

        if arg.bez_hodnoceni:
            continue

        ocekavani = e.get("expectations", [])
        if not ocekavani:
            print(f"[eval-{e['id']}] nemá expectations, přeskočeno hodnocení")
            continue
        hodnotici = (
            "Jsi přísný hodnotitel. Níže je odpověď AI asistenta na zadání uživatele"
            " a seznam očekávání. Pro každé očekávání rozhodni, zda je odpověď splňuje."
            " Odpověz POUZE JSON objektem tvaru"
            ' {"expectations": [{"text": "...", "passed": true, "evidence": "krátké zdůvodnění s citací"}]}'
            " se stejným pořadím očekávání.\n\n"
            f"Zadání uživatele:\n{e['prompt']}\n\n"
            f"Očekávání:\n" + "\n".join(f"{i+1}. {o}" for i, o in enumerate(ocekavani))
            + f"\n\nOdpověď asistenta:\n{odpoved}"
        )
        try:
            znamky = vyrez_json(zavolej_claude(hodnotici, arg.model))["expectations"]
        except Exception as chyba:
            print(f"[eval-{e['id']}] CHYBA hodnocení: {chyba}", file=sys.stderr)
            selhala_zadani.append(e["id"])
            continue
        (cil / "hodnoceni.json").write_text(
            json.dumps(znamky, ensure_ascii=False, indent=2), encoding="utf-8")
        for z in znamky:
            celkem += 1
            splneno += bool(z.get("passed"))
            print(f"  {'✔' if z.get('passed') else '✖'} {z.get('text', '')[:100]}")

    if not arg.bez_hodnoceni and celkem:
        print(f"\nSplněno {splneno} z {celkem} očekávání. Výsledky: {slozka}")
    else:
        print(f"\nOdpovědi uloženy do: {slozka}")
    if selhala_zadani:
        print(f"Zadání s chybou běhu nebo hodnocení: {selhala_zadani}", file=sys.stderr)
        return 2
    return 0 if splneno == celkem else 1


if __name__ == "__main__":
    sys.exit(main())
