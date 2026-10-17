# Changelog skillu placla-pr-clanky

## 0.3.1 (2026-10-17)
Aktualizace podle API z října 2026. Odstraněno varování, ať se asistent nespoléhá na `keyword_urls` a `klicova_slova`: server i schéma konektoru teď shodně používají objekty {keyword, url} a projde i řetězec "slovo | URL" (do té doby řetězce podle schématu končily chybou 500). Popsány hodnoty `links_mode` (1 skloňovat, 5 přesně, 2 ke každému článku, 3 na blogerovi, 4 bez odkazů; bez volby se při párech nastaví 1) a nové očekávání 4 = odpovědi AI. Podklady k publikaci přes API: `text_clanku` se `spolecny_text`, `titulni_fotografie`, `fotky` u poptávky i při akceptaci, nabídky s `instant_publish` a výběr rubriky `id_rubriky`; věta „přílohu API nepodporuje“ upřesněna (docx jen web, fotky přes API).

## 0.3.0 (2026-09-01)
Použitelnost pro laiky a agentury. Nový scénář Ticho po poptávce (nepřicházejí nabídky: kredit, cena, zadání, čas, podpora). Orientace v procesu: asistent na začátku ukáže pět kroků a průběžně říká, kde uživatel je. Výchozí cíl pro začátečníka s malým webem: zmínky o značce. Kontrola kreditu před založením poptávky (bez kreditu poptávka čeká). Minimální měřicí základna pro malou firmu (15 minut) vedle plné základny. Důsledek zmeškané lhůty na schválení (článek se zpravidla proplatí) a časová očekávání po přijetí nabídek v režimu bez konektoru. Přizpůsobení hloubky vysvětlování zkušenému uživateli. Nové bezpečnostní pravidlo 9: před každým zápisem uvést účet, pod kterým se pracuje; agentura má profil per klient a konektor per účet. Profil inzerenta: realistické uložení podle prostředí (Projekt na claude.ai, soubor v Claude Code), nové položky účet a úroveň zkušeností. Tlačítko Kopírovat do schránky u nabídek, zohlednění zprávy blogera u nabídky. Verze reportu pro klienta. README: skilly jen v placených tarifech, opravený slib o ukládání profilu, konektor a agentury. Evals 7 (agentura, více účtů) a 8 (žádné nabídky).

## 0.2.0 (2026-08-31)
Nový `references/integrace.md`: související nástroje (Search Console, GA4, Collabim, Marketing Miner, Semrush, Monitora a další) podle scénářů. Dvojí role: použít nástroj, když je připojený (konektor, API klíč v prostředí, nebo ruční export), a nabídnout uživateli, že nástroj existuje, ve chvíli, kdy by jeho data změnila odpověď. Zásady nabízení: zdarma před placenými, jednou a dost, vždy i cesta bez nástroje, žádné tlačení do útraty; výsledek nabídky se zapisuje do profilu inzerenta. Odkazy ze scénářů Témata a Měření a ze seznamu referenčních souborů.

## 0.1.6 (2026-08-31)
Do výčtu nástrojů konektoru v sekci Tři režimy práce doplněn `odpovez_na_reklamaci` (scénář Schválení ho používal, ve výčtu chyběl). Návod na instalaci v README a soubory v `dist/` už nenesou číslo verze v názvu (`placla-pr-clanky.zip`, `placla-pr-clanky.skill`), aby odkazy a postup platily pro každou verzi; verze se čte z tohoto changelogu.

## 0.1.5 (2026-08-31)
Deterministická kontrola článku: nový `scripts/kontrola_clanku.py` (dostupnost, doména, délka v NS, odkazy, kotvy, zápis značky; bez závislostí) a rozdělení scénáře Schválení na měřitelné a obsahové kontroly. Evals povýšeny z ukázek na testy: každé zadání má ověřitelná očekávání (expectations), přidán runner `evals/run.py` nad Claude Code CLI, nové případy pro kontrolu článku se skriptem (s testovacím souborem `evals/files/clanek-ukazka.html`) a pro odmítnutí paušálního souhlasu dopředu. Odstraněna duplicita čísel mezi SKILL.md a referenčními soubory: lhůty, minimální ceny a podmínky protinávrhu jsou kanonicky v referencích, SKILL.md je uvádí jen v bezpečnostním pravidle 5; přidána zásada, kde se čísla udržují. Do repozitáře přidána licence MIT.

## 0.1.4 (2026-08-31)
Stáří služby uvedeno jako "funguje od roku 2009" místo relativního údaje.

## 0.1.3 (2026-08-31)
Odstraněna konkrétní čísla, která zastarávají (počet webů, roky na trhu): nahrazena obecným "stovky webů" a "přes deset let". Do sluzba-placla.md přidána věta, že aktuální hodnoty (minimální dobití, ceny) ukazuje web a formulář a mají přednost.

## 0.1.2 (2026-08-31)
Zaměření na začátečníky: nový README.md pro člověka (co je skill, instalace do Claude, připojení konektoru krok za krokem, první rozhovor, když něco nefunguje), nový references/slovnicek.md s vysvětlením pojmů, v SKILL.md sekce "Jak mluvit s uživatelem" (jeden krok najednou, vysvětlování pojmů, kde na webu kliknout, bez hantýrky, průvodce začátkem). Aktualizace podle API ze srpna 2026: nižší cena jen u nabídek s příznakem lower_price_allowed a nejméně 75 % nabídnuté ceny; hromadné proplacení přeskakuje obchody s připomínkou; připomínka k proplacenému článku do 2 let otevírá problém; odpověď ve vlákně připomínky nástrojem odpovez_na_reklamaci, eskalace k arbitrovi jen se zdůvodněním a souhlasem; ochrana obsahu zpráv (bez pozdravů, cen a kontaktů, chyba podezrely_obsah a presto_odeslat); seznam obchodů bez filtru vrací jen stavy viditelné na webu; upřesnění idempotence; konektor s oprávněním jen čtení. Šablona připomínky upravena tak, aby prošla ochranou obsahu.

## 0.1.1 (2026-08-29)
Přidán režim konektoru PlaCla (MCP): připojení v Claude.ai, Claude Desktop a Claude Code, mapování nástrojů inzerenta na scénáře (references/api.md, část 0), názvy nástrojů ve scénářích Poptávka, Nabídky a Schválení. Opraveno: důvod odmítnutí nabídky je interní zpětná vazba pro službu PlaCla, blogerovi se neposílá (odmítnutí je tiché). Upozornění na schéma parametrů keyword_urls a klicova_slova v konektoru (pole řetězců vs. objekty {keyword, url}); skill zapisuje kotvy i do textu zadání a poznámky.

## 0.1.0 (2026-08-29)
První verze. SKILL.md se scénáři Plán, Témata, Poptávka, Nabídky, Schválení a Měření, bezpečnostní pravidla pro zápisy, dva režimy práce (bez API, s API). Referenční soubory: sluzba-placla.md (pravidla, formuláře, lhůty, podmínky), brief-poptavky.md (šablony zadání, třináct typů článku, ceny podle cíle, příklady), vyber-webu.md (hodnocení nabídek podle cíle), kontrola-clanku.md (psaní a kontrola článku, šablona připomínky), mereni-podle-cile.md (základna a měření pro tři cíle), api.md (PlaCla API pro inzerenta). Testovací zadání v evals/evals.json.
