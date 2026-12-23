# Měření podle cíle poptávky

Články ve službě PlaCla působí kumulativně: hodnota roste s počtem nezávislých webů v čase a nevyprchá jako placená reklama. Proto se měří jinak než PPC. Přímé prokliky z jednoho článku bývají nízké a nejsou hlavní metrika. Provozovatel nezaručuje počty zobrazení ani prokliků; co lze měřit, je posun v tom, na čem cíl stojí. Cíl Dostat se do odpovědí AI se měří stejně jako cíl zmínky o značce (část 4), hlavním měřítkem je test zmínek v AI.

## Obsah

1. Měřicí základna (před první objednávkou)
2. Evidence článků
3. Cíl Zlepšení ve vyhledávačích (SEO odkazy)
4. Cíl Zvýšení počtu zmínek o značce
5. Cíl Reálné návštěvníky a konverze
6. Časové horizonty a prahy pro rozhodnutí
7. Šablona měsíčního reportu

## 1. Měřicí základna (před první objednávkou)

Bez základny nejde efekt prokázat. Základna má dvě úrovně; vyber podle toho, co uživatel má a zvládne.

### Minimální základna (malá firma bez nástrojů, asi 15 minut)

Zapiš datum a:
1. Test zmínek v AI: 5 dotazů, jak je kladou zákazníci (3 oborové bez značky, 2 se značkou), položené v jednom nebo dvou AI asistentech. Zapiš, zda se značka objevila a co AI doporučila místo ní. Screenshoty s datem.
2. Vyhledání názvu firmy v Google a na Seznamu v anonymním okně: co je na první stránce (vlastní web, profily, cizí články, nic).
3. Otázka "Jak jste se o nás dozvěděli?" u každé nové poptávky nebo objednávky od tohoto dne; stačí sešit nebo sloupec v tabulce.

To stačí k tomu, aby po třech měsících šlo říct, zda se něco pohnulo. Plnou základnu doplňte, až si uživatel nástroje zřídí.

### Plná základna (uživatel s nástroji, agentura)

Zapiš datum a hodnoty:

1. Pozice 10 až 20 cílových klíčových slov a značkových dotazů (Collabim nebo Marketing Miner; bez nástrojů alespoň ruční kontrola v anonymním okně, s vědomím, že je nepřesná).
2. Google Search Console: imprese a prokliky na značkové dotazy (dotazy obsahující název firmy) za posledních 28 dní; celkové imprese cílové stránky.
3. Test zmínek v AI: sada 5 až 10 dotazů (oborové bez značky, například "jaká firma dělá rekonstrukce jader v Brně", a značkové, například "co je [značka]") položená v ChatGPT, Gemini a Perplexity. Zapiš, zda a jak se značka objevila a které zdroje AI citovala. Screenshoty s datem.
4. GA4: přímý provoz, organický provoz a referral za posledních 28 dní; konverze cílové stránky.
5. Odkazový profil cílové stránky a domény (Ahrefs, Collabim, Marketing Miner, Search Console sekce Odkazy): počet odkazujících domén.

Nástroje jsou doporučení; skill funguje i s tím, co uživatel má. Nikdy nedoplňuj chybějící hodnoty odhadem.

## 2. Evidence článků

Veď tabulku (soubor vedle skillu nebo list v tabulkovém editoru): web, URL článku, datum proplacení, cíl, cílová URL, kotva, cena, UTM, poznámka. V režimu B ji lze plnit z nástroje `moje_obchody` se stavem proplaceno, v režimu C z `GET /v1/deals?state=proplaceno` (pole article_url, price, changed_at, demand). Tato evidence je zdroj pro všechna měření.

## 3. Cíl Zlepšení ve vyhledávačích (SEO odkazy)

Co realisticky čekat: placený odkaz bývá označen jako sponsored nebo nofollow, takže přímý přenos autority je omezený. Hlavní přínos je nepřímý: téma a klíčové slovo v kontextu relevantního webu, zmínka značky, provoz a signály důvěryhodnosti. Jeden odkaz zřídka pohne pozicí; sada relevantních odkazů v čase ano. První signály se objevují v řádu 2 až 4 týdnů, posun pozic v řádu 6 až 12 týdnů, plný efekt v řádu měsíců.

Postup:
1. Indexace článku: 1 až 2 týdny po publikaci ověř dotazem site:doména.cz "titulek" nebo přímo v Google. Neindexovaný článek po 4 týdnech: zkontroluj, že je přístupný z hlavní stránky nebo sekce (smluvní povinnost blogera), a pošli připomínku k proplacenému článku (tabulka Proplacené články na Přehledu); běžná komunikace je u proplaceného článku už zavřená.
2. Odkaz: po 1, 3 a 6 měsících ověř, že článek žije, odkaz vede na správnou URL, kotva se nezměnila a stránka vrací 200. Zmizelý nebo změněný článek do dvou let od zaplacení řeš připomínkou u obchodu ve službě PlaCla (otevře se tzv. problém; bloger je povinen článek zobrazovat 24 měsíců; když nenapraví, služba ho vyzve k vrácení odměny a po jejím vrácení vrací cenu článku inzerentovi), případně přes podporu.
3. Pozice: každé 2 týdny zapisuj pozice cílových slov (Collabim, Marketing Miner). Hodnoť trend za 3 měsíce, ne týdenní výkyvy.
4. Search Console: imprese cílové stránky a nové dotazy, na které se stránka zobrazuje. Růst impresí předchází růstu pozic.
5. Odkazový profil: nové odkazující domény v Ahrefs, Collabim nebo Search Console; ověř, že se články objevily.

Metriky autority (DA, DR) jsou pomocné ukazatele třetích stran, ne cíl.

## 4. Cíl Zvýšení počtu zmínek o značce

Co realisticky čekat: zmínky značky na nezávislých webech jsou nejsilnější signál pro viditelnost v AI asistentech a posilují značkové vyhledávání. Efekt je kumulativní a v AI se navíc obnovuje: přítomnost v odpovědích kolísá, proto se testuje opakovaně a kampaň má být průběžná.

Postup:
1. Značkové vyhledávání: v Search Console měsíčně imprese a prokliky na dotazy s názvem značky (filtr dotazu obsahuje značku). Srovnej s výchozím 28denním obdobím. Doplň Google Trends pro značku, pokud má měřitelný objem.
2. Test zmínek v AI: každý měsíc stejná sada dotazů (viz základna) ve stejných nástrojích, stejný den v měsíci, zápis: objevila se značka (ano/ne), v jakém kontextu, které zdroje AI citovala, zda mezi nimi jsou články ze služby PlaCla. Používej dotazy, jak je kladou zákazníci, ne klíčová slova.
3. Počet zmínek: veď počet nezávislých domén, na kterých je značka zmíněná vedle tématu (evidence článků plus monitoring). Placené nástroje pro monitoring médií v ČR: Monitora, Newton Media, Brand24; pro AI viditelnost Otterly, Peec AI, Ahrefs Brand Radar, Semrush AI Toolkit (ověř podporu češtiny). Pro malou firmu stačí ruční test a evidence.
4. Entita značky: jednou za kampaň zkontroluj, že název značky je všude zapsaný stejně (články, web, Google firemní profil, Firmy.cz, LinkedIn) a že web má strukturovaná data Organization s odkazy na profily (sameAs). Konzistentní entita zvyšuje šanci, že AI zmínky spojí s firmou.

Vedlejší metriky: přímý provoz v GA4 (lidé, kteří značku po přečtení článku napíšou do prohlížeče), dotazy typu "[značka] recenze" nebo "[značka] cena" v Search Console.

## 5. Cíl Reálné návštěvníky a konverze

Co realisticky čekat: provoz z článku přichází v prvních dnech po publikaci a pak dlouhodobě z vyhledávání článku. Část efektu je nepřímá: čtenář si značku zapamatuje a přijde později přes vyhledávání nebo přímo. Měř tedy oboje.

Postup:
1. UTM parametry na každý odkaz z článku, kde to web dovolí: utm_source = doména webu, utm_medium = pr-clanek, utm_campaign = téma nebo měsíc. Bez UTM se provoz v GA4 rozpustí do referral nebo direct.
2. GA4: provoz a konverze podle utm_source a utm_campaign; sekce Akvizice provozu. Sleduj i asistované konverze, poslední klik PR podceňuje.
3. Cílová stránka: konverzní poměr cílové stránky před kampaní a během ní; pokud klesá, stránka nevyhovuje očekávání čtenářů z článku.
4. Nepřímý efekt: přímý provoz a značkové vyhledávání v období kampaně (viz cíl zmínky).
5. Jednoduché metody pro malou firmu, které fungují i bez analytiky: promokód uvedený jen v článcích, vyhrazená URL nebo telefonní linka, pole "Jak jste se o nás dozvěděli" v poptávkovém formuláři a jeho měsíční vyhodnocení.

Vyhodnocení: cena za návštěvníka (cena článku děleno návštěvami z článku za 90 dní) a cena za konverzi včetně nepřímých; srovnej s PPC. Připomeň, že článek přináší návštěvy i po skončení období, zatímco reklama po vypnutí přestává.

## 6. Časové horizonty a prahy pro rozhodnutí

1. Po 4 týdnech: články indexované, odkazy funkční, první imprese v Search Console. Pokud články nejsou indexované, řeš přístupnost z webu, ne témata.
2. Po 3 měsících a alespoň 3 až 5 článcích: u SEO rostou imprese a objevují se nové dotazy; u zmínek roste značkové vyhledávání nebo se značka objevila alespoň v jednom AI testu; u konverzí je měřitelný provoz z UTM nebo promokódů.
3. Pokud po 3 měsících neroste nic: přehodnoť témata (příliš komerční, málo konkrétní), výběr webů (relevance, publikum) a cílovou stránku; teprve pak rozpočet.
4. Pokud referral z článků je nízký, ale roste značkové vyhledávání a přímý provoz: kampaň funguje nepřímo, pokračuj.
5. Pokud roste všechno: škáluj kadenci, přidej nové cílové stránky a témata, drž pravidelnost.

## 7. Šablona měsíčního reportu

```
# PR články přes službu PlaCla, report za [měsíc]
Cíl kampaně: [cíl]
Publikováno tento měsíc: [počet] článků, [částka] Kč; celkem od začátku: [počet], [částka]
Indexace a živost: [počet] z [počet] článků indexováno, [počet] zkontrolováno bez závad
Hlavní metrika cíle: [hodnota] (základna [hodnota], minulý měsíc [hodnota])
Vedlejší metriky: značkové dotazy [imprese], přímý provoz [návštěvy], AI test [x z y dotazů se značkou]
Co se osvědčilo: [weby, témata]
Co změnit příští měsíc: [témata, cena, výběr webů]
Rozhodnutí: pokračovat / upravit / pozastavit
```

Verze pro klienta (agentura posílá klientovi): stejná data, jiný jazyk. Bez interních zkratek a bez metrik, které klient nezná; každé číslo s jednou větou, co znamená. Struktura: co jsme tento měsíc udělali (články, weby, částka), kde jsou články k přečtení (odkazy), co se změnilo oproti začátku (jedna až tři čísla se srovnáním se základnou, například "název firmy hledalo o 40 % víc lidí než v červnu"), co to znamená a co navrhujeme dál. Nikdy nepřipisuj kampani výsledky, které nejsou podložené základnou; když je brzy, napiš, že je brzy.
