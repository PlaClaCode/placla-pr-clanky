# placla-pr-clanky – skill pro AI asistenty

Skill (Agent Skill), který naučí AI asistenta – například Claude – pracovat se službou [PlaCla](https://www.placla.cz), českým samoobslužným systémem pro nákup PR článků na stovkách českých a slovenských webů.

Asistent se skillem umí: najít témata článků v otázkách zákazníků, připravit hotovou poptávku do formuláře, vyhodnotit nabídky webů podle cíle kampaně, zkontrolovat dodaný článek před zaplacením, naplánovat kadenci a rozpočet, změřit výsledky a obsluhovat konektor PlaCla (MCP) i REST API. Je psaný pro úplné začátečníky bez znalosti SEO a marketingu.

## Stažení a instalace

**Claude na claude.ai / v aplikaci:** stáhněte [placla-pr-clanky-0.1.5.zip](dist/placla-pr-clanky-0.1.5.zip) a nahrajte ho v Nastavení → Přizpůsobit → Skills. Podrobný postup krok za krokem je v [placla-pr-clanky/README.md](placla-pr-clanky/README.md).

**Claude Code:** rozbalte složku `placla-pr-clanky` do `~/.claude/skills/` (skill všude) nebo do `.claude/skills/` v projektu (jen pro daný projekt).

**Jiní asistenti:** formát je otevřený standard Agent Skills. Pokud ho váš nástroj nepodporuje, použijte obsah [SKILL.md](placla-pr-clanky/SKILL.md) jako pokyny a soubory ze složky [references](placla-pr-clanky/references) jako podklady.

## Konektor PlaCla (MCP)

Skill funguje i bez připojení k účtu, ale nejlépe s konektorem PlaCla: `https://api.placla.cz/mcp`. Návod na připojení je v [placla-pr-clanky/README.md](placla-pr-clanky/README.md) a na https://api.placla.cz/docs/mcp.html.

## Obsah repozitáře

| Cesta | Co obsahuje |
|---|---|
| [placla-pr-clanky/](placla-pr-clanky/) | Zdroj skillu: `SKILL.md`, návod pro člověka `README.md`, referenční soubory |
| [placla-pr-clanky/scripts/](placla-pr-clanky/scripts/) | Deterministická kontrola dodaného článku (`kontrola_clanku.py`, bez závislostí) |
| [placla-pr-clanky/evals/](placla-pr-clanky/evals/) | Testovací zadání s ověřitelnými očekáváními a runner `run.py` (Claude Code CLI) |
| [dist/](dist/) | Zabalené soubory k nahrání do Claude (`.zip`) a ve formátu `.skill` |
| [placla-pr-clanky/CHANGELOG.md](placla-pr-clanky/CHANGELOG.md) | Historie verzí |

## Licence

[MIT](LICENSE) © Wobsah s.r.o.

## Verze a zpětná vazba

Aktuální verze: **0.1.5** (viz [CHANGELOG](placla-pr-clanky/CHANGELOG.md)). Připomínky a náměty posílejte na info@placla.cz nebo založte issue zde na GitHubu.
