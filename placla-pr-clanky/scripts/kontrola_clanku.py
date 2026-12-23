#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Deterministická kontrola dodaného PR článku před proplacením.

Ověří to, co se dá změřit strojově; posouzení obsahu (soulad se zadáním,
pravdivost tvrzení, redakční kvalita) zůstává na asistentovi a uživateli.

Kontroly:
  1. dostupnost   - článek vrací HTTP 200 (jen u --url); přesměrování na jinou
                    adresu vypíše, chybu serveru (404, 500) hlásí jako neprošlo
  2. domena       - článek je na doméně objednaného webu (jen u --url)
  3. delka        - počet znaků textu >= objednané NS x 1800 (u HTML přibližně)
  4. odkaz        - v těle článku je odkaz na cílovou URL, případně s přesnou
                    kotvou; odkaz jen v menu, záhlaví nebo patičce neprojde;
                    informativně vypíše atribut rel (sponsored/nofollow)
  5. znacka       - přesný zápis značky se v textu vyskytuje a není tam zapsaná
                    s jinou velikostí písmen (výskyt uvnitř adresy webu nebo
                    e-mailu se nepočítá)

Příklady:
  python3 kontrola_clanku.py --url https://blog.example.cz/clanek --ns 2 \\
      --odkaz https://www.eshop.cz/kategorie --kotva "robotický vysavač" \\
      --znacka RoboMax
  python3 kontrola_clanku.py --soubor clanek.html --web blog.example.cz --ns 1.5 \\
      --odkaz https://www.eshop.cz/ --znacka PlaCla --json

Návratový kód: 0 = všechny kontroly prošly, 1 = aspoň jedna neprošla,
2 = chyba vstupu nebo stahování. Bez závislostí, jen standardní knihovna.
"""

import argparse
import json
import re
import sys
from html import unescape
from html.parser import HTMLParser
from urllib.parse import urlparse
from urllib.error import HTTPError
from urllib.request import Request, urlopen

NS_ZNAKU = 1800
PRESKAKOVANE_TAGY = {"script", "style", "noscript", "template", "svg", "head"}
BOILERPLATE_TAGY = {"header", "footer", "nav", "aside"}


class Extraktor(HTMLParser):
    """Posbírá viditelný text (zvlášť pro <article>/<main>) a všechny odkazy."""

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.text_vse = []
        self.text_clanek = []
        self.odkazy = []          # {"href":, "text":, "rel":, "v_clanku": bool}
        self._preskakuji = 0
        self._boilerplate = 0
        self._v_clanku = 0
        self._otevrene_a = []
        self._zasobnik_bp = []
        self.ma_clanek = False

    def handle_starttag(self, tag, attrs):
        if tag in PRESKAKOVANE_TAGY:
            self._preskakuji += 1
            return
        # <header> uvnitř článku (titulek, perex) k článku patří, mimo něj je to záhlaví webu
        if tag in BOILERPLATE_TAGY and not (tag == "header" and self._v_clanku):
            self._boilerplate += 1
            self._zasobnik_bp.append(tag)
        if tag in ("article", "main"):
            self._v_clanku += 1
            self.ma_clanek = True
        if tag == "a":
            d = dict(attrs)
            self._otevrene_a.append({
                "href": d.get("href") or "", "rel": d.get("rel") or "",
                "text": [], "v_clanku": self._v_clanku > 0,
                "v_boilerplate": self._boilerplate > 0,
            })

    def handle_endtag(self, tag):
        if tag in PRESKAKOVANE_TAGY and self._preskakuji:
            self._preskakuji -= 1
        if tag in BOILERPLATE_TAGY and self._zasobnik_bp and self._zasobnik_bp[-1] == tag:
            self._zasobnik_bp.pop()
            self._boilerplate -= 1
        if tag in ("article", "main") and self._v_clanku:
            self._v_clanku -= 1
        if tag == "a" and self._otevrene_a:
            a = self._otevrene_a.pop()
            a["text"] = normalizuj_mezery("".join(a["text"]))
            self.odkazy.append(a)

    def handle_data(self, data):
        if self._preskakuji:
            return
        for a in self._otevrene_a:
            a["text"].append(data)
        if not self._boilerplate:
            self.text_vse.append(data)
            if self._v_clanku:
                self.text_clanek.append(data)


def normalizuj_mezery(s):
    return re.sub(r"\s+", " ", s).strip()


def normalizuj_url(u):
    """Pro porovnání: bez schématu, bez www, bez fragmentu, query a lomítka na konci."""
    p = urlparse(u.strip())
    host = (p.netloc or "").lower()
    if host.startswith("www."):
        host = host[4:]
    cesta = unescape(p.path or "").rstrip("/")
    return host + cesta


def bez_www(host):
    host = (host or "").strip().lower()
    return host[4:] if host.startswith("www.") else host


def stahni(url):
    req = Request(url, headers={"User-Agent": "Mozilla/5.0 (kontrola_clanku.py; PlaCla skill)"})
    with urlopen(req, timeout=30) as odp:
        data = odp.read()
        kodovani = "utf-8"
        ct = odp.headers.get("Content-Type", "")
        m = re.search(r"charset=([\w-]+)", ct)
        if m:
            kodovani = m.group(1)
        return odp.status, odp.geturl(), data.decode(kodovani, errors="replace")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0], add_help=True)
    zdroj = ap.add_mutually_exclusive_group(required=True)
    zdroj.add_argument("--url", help="URL dodaného článku")
    zdroj.add_argument("--soubor", help="lokální soubor s článkem (HTML, nebo prostý text)")
    ap.add_argument("--web", help="doména objednaného webu, např. blog.example.cz")
    ap.add_argument("--ns", type=float, help="objednaný rozsah v normostranách (1 NS = 1800 znaků)")
    ap.add_argument("--odkaz", action="append", default=[], help="očekávaná cílová URL odkazu (lze opakovat)")
    ap.add_argument("--kotva", action="append", default=[], help="očekávaná kotva k odkazu ve stejném pořadí (lze opakovat)")
    ap.add_argument("--znacka", action="append", default=[], help="přesný zápis značky (lze opakovat)")
    ap.add_argument("--json", action="store_true", help="strojový výstup místo textového")
    arg = ap.parse_args()
    if arg.kotva and len(arg.kotva) > len(arg.odkaz):
        ap.error("--kotva se váže k --odkaz ve stejném pořadí; zadejte ke každé kotvě i cílovou URL")
    if not (arg.web or arg.ns or arg.odkaz or arg.znacka):
        ap.error("není co kontrolovat: zadejte aspoň jedno z --web, --ns, --odkaz, --znacka")

    vysledky = []   # {"kontrola":, "ok": bool|None, "detail":}  ok=None -> jen informace

    def pridej(kontrola, ok, detail):
        vysledky.append({"kontrola": kontrola, "ok": ok, "detail": detail})

    # --- načtení ---------------------------------------------------------
    konecna_url = arg.url
    if arg.url:
        try:
            status, konecna_url, obsah = stahni(arg.url)
        except HTTPError as e:
            pridej("dostupnost", False, f"HTTP {e.code}: článek na adrese {arg.url} není dostupný; další kontroly neproběhly")
            if arg.json:
                print(json.dumps({"ok": False, "kontroly": vysledky}, ensure_ascii=False, indent=2))
            else:
                print(f"✖ dostupnost: {vysledky[0]['detail']}")
            return 1
        except Exception as e:
            print(f"CHYBA: článek se nepodařilo stáhnout: {e}", file=sys.stderr)
            return 2
        presmerovano = normalizuj_url(konecna_url) != normalizuj_url(arg.url)
        pridej("dostupnost", status == 200,
               f"HTTP {status}" + (f", POZOR: přesměrováno na {konecna_url}" if presmerovano else f", adresa {konecna_url}"))
    else:
        try:
            with open(arg.soubor, encoding="utf-8") as f:
                obsah = f.read()
        except OSError as e:
            print(f"CHYBA: soubor nelze přečíst: {e}", file=sys.stderr)
            return 2

    je_html = bool(re.search(r"<\s*(html|body|p|a|article|div)\b", obsah, re.I))

    if je_html:
        ex = Extraktor()
        ex.feed(obsah)
        text = normalizuj_mezery("".join(ex.text_clanek if ex.text_clanek else ex.text_vse))
        odkazy = ex.odkazy
        zdroj_delky = "text prvku <article>/<main>" if ex.text_clanek else "text stránky bez záhlaví, patičky a menu (přibližně)"
    else:
        text = normalizuj_mezery(obsah)
        odkazy = []
        zdroj_delky = "prostý text"

    # --- doména ----------------------------------------------------------
    if arg.web:
        if arg.url:
            host = bez_www(urlparse(konecna_url).netloc)
            chteny = bez_www(urlparse(arg.web).netloc or arg.web.split("/")[0])
            pridej("domena", host == chteny or host.endswith("." + chteny),
                   f"článek je na {host}, objednáno {chteny}")
        else:
            pridej("domena", None, "u lokálního souboru nelze doménu ověřit; zkontrolujte adresu článku ručně")

    # --- délka ------------------------------------------------------------
    if arg.ns:
        znaku = len(text)
        potreba = int(arg.ns * NS_ZNAKU)
        pridej("delka", znaku >= potreba,
               f"{znaku} znaků = {znaku / NS_ZNAKU:.1f} NS ({zdroj_delky}); objednáno {arg.ns:g} NS = {potreba} znaků")

    # --- odkazy a kotvy ---------------------------------------------------
    for i, cil in enumerate(arg.odkaz):
        kotva = arg.kotva[i] if i < len(arg.kotva) else None
        cil_n = normalizuj_url(cil)
        if je_html:
            vsude = [a for a in odkazy if normalizuj_url(a["href"]) == cil_n]
            # tělo článku: uvnitř <article>/<main>, pokud je stránka má, a nikdy ne v menu, záhlaví, patičce
            shodne = [a for a in vsude if not a["v_boilerplate"] and (a["v_clanku"] or not ex.ma_clanek)]
            if vsude and not shodne:
                pridej("odkaz", False, f"odkaz na {cil} je jen mimo tělo článku (menu, záhlaví, patička nebo postranní sloupec)")
                continue
            if not shodne:
                stejna_domena = sorted({a["href"] for a in odkazy
                                        if normalizuj_url(a["href"]).split("/")[0] == cil_n.split("/")[0]})
                navic = f"; na stejnou doménu vedou: {', '.join(stejna_domena)}" if stejna_domena else ""
                pridej("odkaz", False, f"odkaz na {cil} v článku není{navic}")
                continue
            rel = ", ".join(sorted({a["rel"] for a in shodne if a["rel"]})) or "bez rel"
            pridej("odkaz", True, f"odkaz na {cil} nalezen ({len(shodne)}x, rel: {rel})")
            if kotva:
                kotvy = [a["text"] for a in shodne]
                pridej("kotva", normalizuj_mezery(kotva) in kotvy,
                       f"očekávaná kotva „{kotva}“; nalezené kotvy: " + "; ".join(f"„{k}“" for k in kotvy))
        else:
            t_mala = text.lower()
            if cil_n.lower() in t_mala:
                pridej("odkaz", True, f"prostý text: adresa {cil} je v textu zmíněna; HTML podobu odkazu ověřte na webu")
            elif cil_n.split("/")[0].lower() in t_mala:
                pridej("odkaz", None, f"prostý text: v textu je jen doména {cil_n.split('/')[0]}, ne celá adresa {cil}; odkaz ověřte na webu")
            else:
                pridej("odkaz", False, f"prostý text: adresa {cil} v textu není; odkaz ověřte na webu")
            if kotva:
                pridej("kotva", normalizuj_mezery(kotva) in text, f"výskyt textu kotvy „{kotva}“ v prostém textu")

    # --- značka -----------------------------------------------------------
    for znacka in arg.znacka:
        # výskyt uvnitř slova, adresy webu nebo e-mailu (robomax.cz, info@robomax.cz) není zápis značky
        # (skloňovaný tvar typu „RoboMaxu“ se počítá)
        vzor = r"(?<![\w.@/-])" + re.escape(znacka) + r"(?![\w-]*\.[a-z0-9])"
        vsechny = re.findall(vzor, text, re.IGNORECASE)
        presne = sum(1 for v in vsechny if v == znacka)
        spatne = sorted({v for v in vsechny if v != znacka})
        ok = presne > 0 and not spatne
        detail = f"přesný zápis „{znacka}“ {presne}x"
        if spatne:
            detail += "; CHYBNÉ varianty: " + ", ".join(f"„{v}“" for v in spatne)
        elif presne == 0:
            detail += "; značka se v textu vůbec nevyskytuje"
        pridej("znacka", ok, detail)

    # --- výstup -----------------------------------------------------------
    selhalo = [v for v in vysledky if v["ok"] is False]
    if arg.json:
        print(json.dumps({"ok": not selhalo, "kontroly": vysledky}, ensure_ascii=False, indent=2))
    else:
        for v in vysledky:
            znak = {True: "✔", False: "✖", None: "•"}[v["ok"]]
            print(f"{znak} {v['kontrola']}: {v['detail']}")
        print(f"\nVýsledek: {'vše prošlo' if not selhalo else str(len(selhalo)) + ' kontrol neprošlo'}"
              f" ({len(vysledky)} kontrol). Obsahovou stránku (soulad se zadáním, tvrzení,"
              f" originalitu) posuďte podle references/kontrola-clanku.md.")
    return 1 if selhalo else 0


if __name__ == "__main__":
    sys.exit(main())
