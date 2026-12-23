# Konektor PlaCla (MCP) a REST API pro inzerenta

Služba PlaCla nabízí dvě programová rozhraní se stejnými pravidly (kredit, stavy, minima cen, idempotence): konektor MCP pro AI asistenty na `https://api.placla.cz/mcp` a REST API v1 na `https://api.placla.cz/v1`. Dokumentace: https://api.placla.cz/docs/ (reference), https://api.placla.cz/docs/mcp.html (konektor), https://api.placla.cz/docs/changelog.html.

## Obsah

0. Konektor PlaCla (MCP): připojení a nástroje inzerenta
1. Klíč, oprávnění, bezpečnost
2. Volání, chyby, limity, idempotence
3. Účet a kredit
4. Poptávky
5. Nabídky
6. Obchody (objednávky), schválení, připomínky, zprávy
7. Webhooky
8. Stavy obchodu
9. Typický průběh v Claude Code

## 0. Konektor PlaCla (MCP): připojení a nástroje inzerenta

Připojení:
1. Claude.ai a Claude Desktop: Nastavení, Konektory, Přidat vlastní konektor, adresa `https://api.placla.cz/mcp`. Otevře se stránka služby PlaCla, uživatel se přihlásí a klikne Povolit. V účtu vznikne API klíč pojmenovaný podle aplikace; smazáním klíče v nastavení účtu se asistent odpojí. Konektor může požádat jen o oprávnění čtení (pak nic nemění ani neutrácí); bez uvedení je oprávnění čtení i zápis. Aktivní připojení nevyprší, opuštěné po 90 dnech.
2. Claude Code: `claude mcp add --transport http placla https://api.placla.cz/mcp --header "Authorization: Bearer <klíč>"` (klíč z nastavení účtu, sekce API klíče).
3. Ostatní klienti: typ Streamable HTTP, stejná adresa, hlavička Authorization s klíčem.

Nástroje inzerenta a jejich použití ve scénářích (parametry podle schématu nástroje):
1. `muj_ucet` (bez parametrů): jméno, role, kredit dostupný a blokovaný. Volej na začátku sezení.
2. `stav_kreditu` (bez parametrů): zůstatek, blokace, útrata po měsících, poslední pohyby. Pro reporty a před přijímáním nabídek.
3. `dobij_kredit` (castka): proforma na dobití převodem, vrátí platební údaje a QR. Kartou jen na webu. Zápis se souhlasem.
4. `zaloz_poptavku` (kind, name, url, description, price, ns, keywords, expectation, links_mode, keyword_urls; u publication navíc text_clanku, spolecny_text, titulni_fotografie, fotky): založí poptávku, vzniká rovnou aktivní. `price` je cena za celý článek (cena za NS krát rozsah). `expectation` posílej jako "1", "4", "2", "3" nebo "0" (SEO odkazy, odpovědi AI, zmínky, konverze, jiné), API to převede na text formuláře. `keywords` jako text oddělený čárkou. `links_mode`: 1 bloger může klíčová slova skloňovat, 5 musí je dodržet přesně, 2 doplním ke každému článku zvlášť, 3 na uvážení blogera, 4 bez odkazů. `keyword_urls` je seznam objektů `{keyword, url}` (od 17. 10. 2026 projde i řetězec "slovo | URL"); bez `links_mode` se při zadaných párech nastaví 1. Páry do textu `description` neopisuj; služba je bere z `keyword_urls` a podle nich článek kontroluje. U druhu publication lze hotový článek uložit rovnou k poptávce: `spolecny_text: true` s `text_clanku` (HTML, nadpis jako první h1, fotky na místech značek [foto1], [foto2]) a `fotky` [{n, data}] (n = 0 titulní fotografie, 1 až 5 fotky ke značkám, data = JPG v base64 do 2 MB); `titulni_fotografie` = bloger (nechá se na blogerovi), jedna (stejná pro všechny články), kazda (ke každé akceptaci jiná).
5. `sprava_poptavky` (id_poptavky, akce aktivovat nebo deaktivovat).
6. `nabidky_k_rozhodnuti` (id_poptavky): otevřené nabídky s metrikami webu (viz část 5 níže). U poptávky pouze publikace má nabídka `instant_publish` (web vydá článek automaticky do několika sekund po akceptaci) a `categories` (rubriky webu k výběru).
7. `akceptuj_nabidku` (id_nabidky, cena?, sluzby?, klicova_slova?, poznamka?, text_clanku?, fotky?, id_rubriky?): závazná objednávka, blokuje kredit; inzerent ji pak sám stornovat nemůže. Nižší cena jen u nabídek s lower_price_allowed (jinak chyba nizsi_cena_nepovolena), nejméně 75 % nabídnuté ceny (jinak chyba cena_pod_minimem). U druhu publication je `text_clanku` povinný (pokud není uložený u poptávky přes spolecny_text), `fotky` [{n, data}] jako u poptávky a u nabídky s instant_publish volitelně `id_rubriky` z `categories`. `klicova_slova` pro volbu "doplním ke každému článku" je seznam objektů `{keyword, url}` (projde i řetězec "slovo | URL").
8. `odmitni_nabidku` (id_nabidky, hodnoceni?, prijatelna_cena?): tiché odmítnutí, blogerovi se neposílá žádná zpráva. `hodnoceni` je kód důvodu: 1 netematický web, 2 nekvalitní web, 3 jiný důvod, 4 drahá nabídka; u kódu 4 je povinná `prijatelna_cena` (cena, která by byla přijatelná, jinak chyba chybi_cena). Tuto cenu bloger u odmítnuté nabídky může vidět.
9. `odloz_nabidku` (id_nabidky, akce odlozit nebo vratit).
10. `blokuj_blog` (id_nabidky): zablokuje web, který nabídku podal, a smaže jeho otevřené nabídky.
11. `moje_obchody` (stav?, zmeneno_od?, strana?): seznam obchodů. Na filtr `stav` se nespoléhej (v prosinci 2026 ho konektor ignoroval a vracel všechny viditelné obchody): výsledek si vždy přefiltruj sám podle pole `state` každého obchodu, pro kontrolu ke_schvaleni, pro evidenci proplaceno.
12. `detail_obchodu` (id_dealu): detail včetně plného zadání poptávky a URL článku.
13. `proplat_clanek` (id_dealu, nebo vse true): nevratné proplacení. `vse` jen po kontrole všech článků a výslovném souhlasu; obchody s otevřenou připomínkou hromadné proplacení přeskočí, ty se proplácejí jednotlivě.
14. `reklamuj_clanek` (id_dealu, text, presto_odeslat?): připomínka nebo reklamace k článku ve stavu ke_schvaleni; u článku proplaceného před méně než 2 lety otevře problém. `odpovez_na_reklamaci` (id_dealu, text, arbitration?, presto_odeslat?): příspěvek do vlákna připomínky; `arbitration: true` předá spor arbitrovi PlaCly (jen stav ke_schvaleni, nejméně 50 znaků zdůvodnění, výslovný souhlas uživatele).
15. Storno přijaté objednávky inzerent nemá, v konektoru ani v REST API (od 19. 12. 2026). Když web článek do termínu nedodá, objednávku posoudí správce PlaCly a kredit se odblokuje.
16. `ohodnot_clanek` (id_dealu, hodnoceni 1 až 5): dodatečné hodnocení proplaceného článku.
17. `zpravy_k_obchodu` (id_dealu) a `napis_zpravu` (id_dealu, text, presto_odeslat?): komunikace k nabídce nebo běžícímu obchodu; k uzavřenému obchodu (proplacený, neproplacený po arbitráži, zrušený, storno) psát nelze. `zpravy_k_obchodu` čte zprávy i vlákno připomínky najednou a u obchodu, který ještě není dodaný, může skončit chybou obchod_uzavren; nepovažuj to za důkaz, že zprávy nejsou, a požádej uživatele, ať se podívá do komunikace k objednávce na webu.

Seznam ani detail vlastních poptávek konektor nečte (`sprava_poptavky` umí jen aktivovat a deaktivovat). Id poptávky znáš z odpovědi `zaloz_poptavku` nebo z obchodů; stav poptávky ověří uživatel na Přehledu, v režimu C `GET /demands`.

Ochrana obsahu zpráv a připomínek: server text kontroluje (zdvořilostní fráze jako pozdrav a rozloučení, zmínky o penězích, e-mailové adresy, podpisy) a vrátí chybu podezrely_obsah se seznamem nálezů a radami. Postup: nálezy předlož uživateli, text uprav, nebo jen s jeho výslovným souhlasem zopakuj volání s `presto_odeslat: true`.

Opakované doručení téže zprávy klientem po síťové chybě akci neprovede dvakrát; nové volání nástroje se ale provede znovu, proto po nejasném výsledku nejdřív ověř stav čtením (`moje_obchody`, `muj_ucet`) a zápis neopakuj naslepo. Chyby API přicházejí jako čitelný text; při `nedostatecny_kredit` nabídni dobití. Faktury, platba kartou, webhooky a založení blogu zůstávají na webu nebo v REST API.

## 1. Klíč, oprávnění, bezpečnost

1. Klíč vytvoří uživatel na sluzba.placla.cz v nastavení účtu, sekce API klíče. Volí oprávnění "čtení" (read) nebo "čtení + zápis" (read write). Klíč se zobrazí jen jednou a lze ho kdykoli zneplatnit; účet může mít nejvýš 5 aktivních klíčů.
2. Klíč se posílá v hlavičce `Authorization: Bearer <klíč>`. Je to heslo: neukládej ho do souborů projektu, do skriptů ani do výstupů. Používej proměnnou prostředí `PLACLA_API_KEY` a v příkazech ji jen odkazuj.
3. Ověření na začátku sezení: `GET /me` vrátí id, login, role (inzerent), scopes a kredit (available, blocked). Pokud role není inzerent nebo chybí scope write, řekni to a nepokoušej se o zápisy.
4. Jeden klíč patří jednomu účtu. Agentura s více klientskými účty má více klíčů; ve skriptech je rozliš názvem proměnné (například `PLACLA_API_KEY_KLIENT1`) a vždy řekni, pod kterým účtem pracuješ.

## 2. Volání, chyby, limity, idempotence

1. Základní příkaz (čtení):
```
curl -s -H "Authorization: Bearer $PLACLA_API_KEY" https://api.placla.cz/v1/me
```
2. Zápis s JSON tělem:
```
curl -s -X POST -H "Authorization: Bearer $PLACLA_API_KEY" -H "Content-Type: application/json" \
  -H "Idempotency-Key: poptavka-2026-09-rekonstrukce-01" \
  -d '{...}' https://api.placla.cz/v1/demands
```
3. Chyby mají tvar `{"error": {"code": "...", "message": "...", "support_code": "PC-XXXXXX"}}`. Kód support_code cituj uživateli, když se obrací na podporu.
4. Limit 60 požadavků za minutu na klíč; při 429 respektuj hlavičku Retry-After.
5. Idempotency-Key: u každého zápisu (přijetí nabídky, proplacení, založení poptávky) přidej vlastní řetězec 8 až 100 znaků (jen písmena bez diakritiky, číslice, tečka, pomlčka a podtržítko). Opakování se stejným klíčem vrátí původní odpověď a akce se neprovede dvakrát; odpovědi se uchovávají 7 dní. Klíč je vázaný na konkrétní požadavek (stejný klíč pro jiný požadavek vrátí 422). Odmítnuté operace se neuchovávají, takže po opravě vstupu lze volat znovu se stejným klíčem; výjimkou je odpověď 409 (například pozastavená poptávka nebo špatný stav), která se uchová také, a po odstranění příčiny je proto třeba nový klíč. Klíč tvoř popisně a jedinečně (typ akce, id, datum).
6. Stránkování seznamů obchodů, pokladny a historie: `strana` (od 1) a `na_stranu` (výchozí 50, maximum 200); odpověď obsahuje `celkem`. Seznam poptávek a nabídek se nestránkuje.
7. Neznámá pole v odpovědích a neznámé názvy událostí ignoruj; API je smí přidávat bez ohlášení. Názvy a typy existujících polí se v /v1 nemění.

## 3. Účet a kredit

1. `GET /me`: identita, scopes, kredit dostupný a blokovaný.
2. `GET /credit/transactions`: pokladní deník (dobití, odečtení, vratky), posledních 100 záznamů.
3. `GET /logs`: historie účtu s částkami včetně blokací při přijetí nabídky, posledních 100 záznamů.
4. `GET /spend?rok=2026`: útrata po měsících `{spend_monthly: [{month, articles, amount}]}`; hodí se do reportů.
5. `GET /invoices`: vystavené faktury a nezaplacené proformy s odkazy, platebními údaji a QR.
6. `POST /credit/top-up` s tělem `{"amount": 3000}` (Kč bez DPH, minimum 1 500): vystaví proformu pro bankovní převod a vrátí variabilní symbol, částku s DPH, číslo účtu, odkaz na proformu a QR. Platba kartou jde jen na webu. Dobití je zápis se souhlasem uživatele; s `allow_duplicate: true` vystaví proformu i při existující nezaplacené na stejnou částku.

## 4. Poptávky

1. `GET /demands`: vlastní poptávky s počty nabídek a obchodů. `GET /demands/{id}`: detail.
2. `POST /demands`: založení poptávky. Vzniká vždy aktivní; webům se ale nabízí, až když kredit pokryje cenu jednoho článku. Běžnou poptávku pak vidí všichni blogeři (VIP jen vybrané weby, writing jen redakce), proto vždy až po výslovném souhlasu. Tělo:
```
{
  "kind": "standard",            // standard | vip | publication | writing
  "name": "Kolik stojí rekonstrukce bytového jádra v roce 2026",
  "url": "https://www.priklad.cz/rekonstrukce-bytoveho-jadra",
  "price": 1200,                 // cena za článek v Kč = cena za NS krát ns; minima podle druhu; u writing se ignoruje
  "ns": 1.5,                     // rozsah v NS; u publication vždy 1
  "keywords": "rekonstrukce bytového jádra, cena rekonstrukce jádra, zděné jádro",   // povinné kromě publication
  "expectation": "2",            // 1 = SEO odkazy, 4 = odpovědi AI, 2 = zmínky o značce, 3 = návštěvníci a konverze, 0 = jiné (nebo text)
  "links_mode": 1,               // 5 přesná slova, 1 se skloňováním, 2 doplním u každého článku, 3 na uvážení blogera, 4 bez odkazů
  "keyword_urls": [ {"keyword": "rekonstrukce bytového jádra", "url": "https://www.priklad.cz/rekonstrukce-bytoveho-jadra"} ],  // jen u links_mode 1 a 5; bez links_mode se nastaví 1
  "description": "..."           // podrobné zadání; formulář chce minimum 250 znaků (publication 150), API ho nevynucuje, přesto ho dodrž
}
```
U druhu publication navíc `shared_text: true` s `article_text` (HTML článku, nadpis jako první h1, fotky na místech značek [foto1]…), `title_photo` (bloger | shared | each) a `photos` [{n, data}] (n = 0 titulní, 1 až 5 ke značkám, JPG v base64 do 2 MB). `GET /demands/{id}` je vrací v `materials`.
Odpověď: `{id, kind, state: aktivni, vip, price, name}`. Pozor: `price` v API je cena za celý článek, ve formuláři se zadává cena za 1 NS. Přepočítej a řekni uživateli obě čísla.
3. `POST /demands/{id}/activate` (vyžaduje kredit alespoň ve výši ceny) a `POST /demands/{id}/deactivate`.
4. Příloha (docx, logo) jde jen přes web. Fotky k článku u druhu pouze publikace posílej přes `photos` (u poptávky nebo při přijetí nabídky); ostatní podklady poznámkou při přijetí nabídky nebo zprávou k obchodu.

## 5. Nabídky

1. `GET /demands/{id}/offers`: otevřené nabídky; `?state=odlozene` vrátí odložené. Každá položka: `id` (id nabídky, používá se v akcích níže), `state` (nabidnuto nebo nabidnuto_vyssi), `price`, `deferred`, `blog` {id, name, url, description, monthly_visitors, da, pa, spam, score = PlaClaRank, verdict = gold | silver | bronze | fail}; u poptávky pouze publikace navíc `instant_publish` (web vydá článek automaticky hned po akceptaci) a `categories` [{id, name, default}] k výběru rubriky. Verdikt fail znamená Neprošel sítem.
2. `POST /offers/{id}/accept`: přijetí (blokuje kredit). Tělo je volitelné: `price` (nižší cena, nejméně 75 % nabídnuté ceny, jen u nabídek s lower_price_allowed), `services` (id doplňkových služeb), `keywords` (páry `{keyword, url}` u volby "doplním ke každému článku"; projde i řetězec "slovo | URL"), `note` (poznámka blogerovi), `article_text` (povinné u druhu publication, pokud není uložený u poptávky), `photos` [{n, data}] a `category_id` (jen u nabídky s instant_publish, z categories). Odpověď `{id, state, price, credit_remaining, instant_publish}`. Používej Idempotency-Key.
3. `POST /offers/{id}/decline` s tělem `{"rating": 1}`: `rating` je kód důvodu jako ve formuláři (1 netematický web, 2 nekvalitní web, 3 jiný důvod, 4 drahá nabídka), u kódu 4 je povinné `fair_price` (cena, která by byla přijatelná; jinak 422 chybi_cena). Volitelný text `reason` se bez kódu uloží jako jiný důvod. Důvod je zpětná vazba pro službu PlaCla a blogerovi se žádná zpráva neposílá; text důvodu nebo přijatelnou cenu si ale bloger u odmítnuté nabídky přečte, proto piš věcně.
4. `POST /offers/{id}/defer` a `POST /offers/{id}/restore`: odložení a vrácení.
5. `POST /offers/{id}/block`: blokace webu pro všechny poptávky; smaže jeho otevřené nabídky. Jen po výslovném souhlasu.
6. Nové nabídky chodí webhookem `offer.created`, nebo je zjistíš opakovaným čtením seznamu.

## 6. Obchody (objednávky), schválení, připomínky, zprávy

1. `GET /deals`: seznam obchodů s filtry `state`, `blog_id`, `demand_id`, `zmeneno_od` (datum a čas; přírůstková synchronizace) a stránkováním. Bez filtru state vrací jen stavy viditelné na webu (nabídky, běžící, ke schválení, arbitráž, proplacené za poslední 2 roky); odmítnuté, zrušené a archivované jen s výslovným `state`. Pole obchodu zahrnují id, state, blog (id, name; URL webu je jen u nabídek), demand (name, id), price, ns, express_hours, article_url, changed_at, rating, claim, unread_messages, services.
2. `GET /deals/{id}`: detail včetně plného zadání poptávky (keywords, keyword_urls, links_mode, description, expectation, ns, publication, attachment).
3. Kontrola článku: stáhni `article_url` z obchodu ve stavu ke_schvaleni a projdi `references/kontrola-clanku.md`. Hlídej lhůtu 4 dnů od dodání; čas dodání API nevrací, `changed_at` (poslední změna obchodu) ber jako nejlepší odhad a při pochybnosti počítej s kratší rezervou.
4. `POST /deals/{id}/payout`: proplacení, nevratné. Volitelně `ratings` (4 hodnoty hodnocení). Vrací `{id, state, price, blogger_reward}`. Opakování vrátí 409 jiz_proplaceno. Vždy Idempotency-Key a výslovný souhlas s konkrétním obchodem a částkou.
5. `POST /deals/payout` s `{"ids": [..]}` nebo `{"all": true}`: hromadné proplacení obchodů ke schválení; `all` přeskočí obchody s připomínkou a jedním voláním proplatí nejvýš 100 obchodů. Používej jen tehdy, když uživatel všechny články zkontroloval a výslovně chce proplatit vše; vypiš mu seznam a částku.
6. `POST /deals/{id}/claim` s `{"text": "..."}`: připomínka nebo reklamace článku; bloger dostane e-mail a webhook. U článku proplaceného před méně než 2 lety otevře problém. Text připrav podle šablony v `references/kontrola-clanku.md` a počítej s ochranou obsahu (viz část 0). `GET /deals/{id}/claims` vrátí aktuální vlákno (`?oznacit_prectene=1` označí jako přečtené); u uzavřených obchodů vrací 409 obchod_uzavren.
7. Storno přijaté objednávky inzerentem API nemá: `POST /deals/{id}/cancel` vrací od 19. 12. 2026 chybu 410 storno_zruseno. Když web článek do termínu nedodá, objednávku posoudí správce PlaCly a kredit se odblokuje.
8. `POST /deals/{id}/rating` s `{"rating": 1..5}`: hodnocení proplaceného obchodu, jen jednou.
9. `GET /deals/{id}/messages` a `POST /deals/{id}/messages` s `{"text": "..."}`: komunikace k nabídce nebo běžícímu obchodu; protistrana dostane e-mail a webhook. U uzavřených obchodů (proplacený, neproplacený po arbitráži, zrušený, storno) je komunikace zavřená (409). Komunikace s blogery jde vždy přes službu PlaCla, ne mimo ni.

## 7. Webhooky

1. `PUT /webhook` s `{"url": "https://..."}` nastaví URL a jednorázově vrátí `secret`; `GET /webhook` ukáže nastavení, `DELETE /webhook` vypne, `POST /webhook/rotate-secret` vydá nový secret, `POST /webhook/test` pošle zkušební zprávu, `GET /webhook/deliveries` posledních 50 doručení.
2. Podpis: hlavička `X-PlaCla-Signature` je hex HMAC-SHA256 těla se secretem. Vždy ověřuj.
3. Události pro inzerenta: `offer.created` (nová nabídka k poptávce), `deal.refunded` (cena článku vrácena na kredit), `claim.created` a `message.created` (od protistrany). Neznámé události ignoruj.
4. Doručení se opakuje při neúspěchu (5, 10, 20 a 40 minut, nejvýše 5 pokusů). Nastavení webhooku je zápis se souhlasem uživatele; bez vlastního serveru stačí pravidelné čtení seznamů.

## 8. Stavy obchodu

`nabidnuto` (nabídka za cenu poptávky), `nabidnuto_vyssi` (nabídka s vyšší cenou), `akceptovano` (přijato, bloger píše, kredit blokován), `ke_schvaleni` (článek dodán, běží lhůta 4 dnů), `proplaceno` (schváleno, kredit odečten), `odmitnuto` (nabídka odmítnuta inzerentem), `zruseno` (poptávka odmítnuta blogerem, nabídka zrušena nebo přijatá objednávka stornována webem), `storno` (nedodání po termínu, stornoval správce), `arbitraz` a `arbitraz_neproplaceno` (řešení sporů), `proplaceno_text` (proplacený text redakce).

## 9. Typický průběh v Claude Code

1. Ověření: `GET /me`, vypiš roli, scopes a kredit.
2. Poptávka: připrav pole podle `references/brief-poptavky.md`, ukaž je, po souhlasu `POST /demands` s Idempotency-Key, vypiš id a připomeň, že je aktivní.
3. Nabídky: `GET /demands/{id}/offers`, vyhodnoť podle `references/vyber-webu.md`, ukaž tabulku, po souhlasu u každé nabídky zvlášť accept / defer / decline / block. Po každém přijetí vypiš credit_remaining.
4. Sledování: `GET /deals?demand_id={id}` (nebo `zmeneno_od` od posledního čtení); obchody ke_schvaleni zkontroluj podle `references/kontrola-clanku.md` a upozorni na lhůtu.
5. Schválení: po souhlasu `POST /deals/{id}/payout` s Idempotency-Key, nebo `POST /deals/{id}/claim` s textem připomínky. Po proplacení nabídni hodnocení.
6. Evidence a měření: proplacené obchody (article_url, price, changed_at) zapisuj do evidence článků a pokračuj podle `references/mereni-podle-cile.md`. Útrata pro report: `GET /spend`.
