# Výběr webů z nabídek

Princip: PlaClaRank a verdikt hodnotí, zda je web důvěryhodný a zda má zdravý odkazový profil. Neříkají, zda se web hodí k tématu poptávky a k publiku inzerenta. Proto výběr probíhá ve dvou stupních: nejdřív kvalita podle cíle, potom tematická shoda. Teprve obojí dohromady dává doporučení.

## Obsah

1. Vstupní data
2. Stupeň 1: kvalita podle cíle
3. Stupeň 2: tematická shoda
4. Cena, vyšší nabídky, nižší cena
5. Diverzifikace a opakování
6. Výstup doporučení
7. Důvody odmítnutí a blokace

## 1. Vstupní data

Režim A (bez API): tlačítko "Export" na stránce nabídek (CSV, XLSX nebo Kopírovat do schránky; všechny tři cesty dávají stejné sloupce) se sloupci Název, URL, Cena (Kč), DA, PA, UIP/měs., PlaClaRank, Spam %, Domény, Stránky. Exportují se jen nabídky, které jsou právě zobrazené po filtru. Export neobsahuje úroveň webu (verdikt) ani popis webu; úroveň odvoď z PlaClaRanku (viz stupeň 1) a popis si nech vložit nebo web otevři. Pokud uživatel vloží text stránky s nabídkami, obsahuje i úroveň webu, popis, trend DA a štítek, že na webu už inzeroval. Na stránce se verdikt jmenuje Úroveň webu.

Režim B (konektor PlaCla) a C (REST API): nástroj `nabidky_k_rozhodnuti` i `GET /v1/demands/{id}/offers` vrací u každé nabídky id, state (nabidnuto nebo nabidnuto_vyssi), price, deferred, lower_price_allowed a blog s poli id, name, url, description, monthly_visitors, da, pa, spam, score (PlaClaRank), verdict (gold, silver, bronze, fail). Odkazující domény, indexované stránky a trend API pro inzerenta nevrací; pokud je potřebuješ, požádej uživatele o export z webu.

Pokud chybí PlaClaRank i verdikt, nehodnoť kvalitu, jen relevanci, a řekni to.

## 2. Stupeň 1: kvalita podle cíle

Společné pravidlo: verdikt "Neprošel sítem" (fail) nebo PlaClaRank pod 40 znamená Odmítnout pro všechny cíle, pokud uživatel výslovně nechce jinak (například lokální web s malým, ale přesným publikem). Spam skóre nad 30 % je varování, nad 60 % důvod k odmítnutí. Spam skóre je metrika třetí strany, u webů s vysokou DA bývá nespolehlivá; berte ji v kontextu ostatních signálů.

Převod PlaClaRanku na úroveň webu, když úroveň chybí: 80 až 100 Zlatý, 60 až 79 Stříbrný, 40 až 59 Bronzový, 0 až 39 Neprošel sítem. Pásma se nepřekrývají, úroveň vzniká z kontrol odkazového profilu a skóre se do jejího pásma dopočítává.

Cíl Zlepšení ve vyhledávačích (SEO odkazy)
1. Preferuj verdikt Zlatý nebo Stříbrný, PlaClaRank 60+, DA 20+.
2. Odkazující domény 100+ a zdravý poměr k DA (v kontrolách "přirozený odkazový profil"). Málo domén při vysoké DA je znak PBN nebo expirované domény.
3. Nízká odkazová štědrost webu (kontrola "propensity"): čím víc web odkazuje ven, tím menší váha vašeho odkazu.
4. Návštěvnost je druhotná, ale web bez návštěvnosti bývá web bez reálného obsahu.
5. Bronzový verdikt jen při výborné tematické shodě a nízké ceně.

Cíl Zvýšení počtu zmínek o značce a cíl Dostat se do odpovědí AI
1. Rozhoduje počet nezávislých relevantních domén, na kterých se značka objeví vedle tématu. Preferuj více webů se Stříbrným nebo Bronzovým verdiktem s tematickou shodou před jedním drahým Zlatým webem mimo obor.
2. Návštěvnost alespoň v tisících měsíčně (reálné publikum, které značku uvidí), spam do 30 %.
3. Vyhni se webům, které jsou zjevně jen prodejní plochou článků (vysoký podíl PR obsahu, mnoho odchozích odkazů, kontrola "hodně odchozích odkazů").
4. Pro viditelnost v AI asistentech platí totéž: AI čerpají z článků na známých webech, které vyhledávače považují za důvěryhodné; pokud se o firmě nepíše, AI o ní neví. Zmínka na několika různých relevantních doménách má větší váhu než jedna zmínka na velkém webu.

Cíl Reálné návštěvníky a konverze
1. Rozhoduje návštěvnost a publikum: preferuj weby s 10 000+ návštěvníky měsíčně, u úzkého oboru i méně, pokud publikum přesně sedí.
2. Tematická shoda musí být přímá (čtenář webu je zároveň zákazník inzerenta).
3. Verdikt alespoň Bronzový; kvalita odkazového profilu je zde druhotná.
4. Zvaž doplňkovou službu delšího článku, pokud ji web nabízí, a sdílení na sociálních sítích webu.

## 3. Stupeň 2: tematická shoda

Posuď z názvu, URL a popisu webu, a pokud můžeš, z úvodní stránky webu (rubriky, poslední články). Tři úrovně:

1. Přímý obor: web píše o tom, co inzerent dělá, nebo pro lidi, kteří to řeší (web o bydlení pro rekonstrukce, web pro podnikatele pro účetnictví).
2. Příbuzné publikum: web píše o něčem jiném, ale čtenář je stejný člověk ve stejné situaci (magazín pro rodiče a e-shop s dětským zbožím; web o hypotékách a rekonstrukce).
3. Nesouvisí: obecné zpravodajství bez odpovídající rubriky, zábava, cizí obor, weby bez zřetelného zaměření.

Pravidla: úroveň 3 znamená Odmítnout s důvodem "netematický web k poptávce" bez ohledu na kvalitu, u cíle SEO odkazy výjimečně Odložit, pokud jde o Zlatý web a poptávka je obecná. Úroveň 2 je Přijmout jen u kvalitních webů a za rozumnou cenu. Úroveň 1 je kandidát na Přijmout, pokud prošel stupněm 1.

Varovné znaky bez ohledu na metriky: popis webu slibuje "publikujeme cokoli", web má v názvu obecná slova bez tématu, poslední články jsou samé PR články, obsah je zjevně generovaný, web má jinou jazykovou mutaci než publikum inzerenta (slovenský web pro české publikum může být v pořádku u zmínek, méně u konverzí).

## 4. Cena, vyšší nabídky, nižší cena

1. Cena poptávky je základ. Nabídka se stejnou cenou od kvalitního relevantního webu je dobrá cena.
2. Vyšší nabídka (stav nabidnuto_vyssi): posuď, zda kvalita a relevance navýšení ospravedlňují. Orientačně: Zlatý verdikt s přímou tematickou shodou a reálnou návštěvností ospravedlní i dvojnásobek; Bronzový web s příbuzným publikem navýšení neospravedlní.
3. Přijetí s nižší cenou: jen pokud to web povolil (v API příznak lower_price_allowed). Nejde o protinávrh, který by bloger schvaloval: objednávka vzniká hned za nižší cenu. Na webu se tlačítko Přijmout s nižší cenou ukazuje u nabídek dražších, než je cena poptávky, a nejnižší možná částka je 75 % ceny poptávky; v konektoru a API je hranice 75 % nabídnuté ceny. Přesnou spodní hranici proto neslibuj, ukáže ji služba. Používej u webů, které jsou relevantní, ale metrikami slabší, než odpovídá ceně. V poznámce blogerovi uveď jen věcný důvod k článku, bez pozdravu a bez uvádění částek.
4. Nikdy nepoměřuj jen cenu za článek. Srovnávej cenu s hodnotou pro cíl: u SEO cena za kvalitní relevantní doménu, u zmínek cena za jednu relevantní doménu, u konverzí cena za tisíc návštěvníků webu.
5. Hlídej kredit: přijetí blokuje cenu; API vrací credit_remaining. Když kredit nestačí, nejdřív dobít.

## 5. Diverzifikace a opakování

1. Preferuj weby, kde inzerent ještě neinzeroval (filtr Jen weby, kde jsem ještě neinzeroval; weby, kde už článek vyšel, mají štítek), protože každá nová doména přidává nezávislý signál.
2. Opakování na stejném webu má smysl u cíle návštěvníci a konverze (publikum, které reaguje) a u budování rubriky nebo seriálu; u SEO odkazů druhý odkaz ze stejné domény přidává málo.
3. Rozprostři kampaň v čase: pravidelně několik článků měsíčně, ne všechny nabídky najednou.

## 6. Výstup doporučení

Vždy tabulka a pod ní krátké shrnutí. Sloupce: Web, Cena, Kvalita (verdikt, PlaClaRank, DA, spam, návštěvnost), Tematická shoda (1 až 3 slovy), Doporučení (Přijmout / Odložit / Odmítnout), Důvod (jedna věta).

Pod tabulkou: kolik článků doporučuješ přijmout teď, celková blokovaná částka, zda stačí kredit, co odložit na další měsíc a proč. Poté počkej na rozhodnutí uživatele. Každé přijetí, odložení, odmítnutí a blokace je samostatná akce s jeho souhlasem.

Příklad řádku: "Bydlenimagazin.cz | 1 200 Kč (poptávka 1 000) | Stříbrný, 71, DA 28, spam 8 %, 22 000/měs | přímý obor | Přijmout | relevantní publikum, navýšení odpovídá návštěvnosti".

## 7. Důvody odmítnutí a blokace

Formulář nabízí důvody: netematický web, nekvalitní web, příliš drahá (uveď, jaká cena by byla adekvátní), jiné. Důvod slouží službě PlaCla jako zpětná vazba; odmítnutí je vůči blogerovi tiché, žádná zpráva mu nejde a nenavrhuj uživateli psát blogerovi vysvětlení. Uvedenou adekvátní cenu ale bloger u odmítnuté nabídky může vidět. Nástroj konektoru `odmitni_nabidku` přenáší důvod jako kód v parametru `hodnoceni` (1 netematický web, 2 nekvalitní web, 3 jiný důvod, 4 drahá nabídka; u kódu 4 je povinná `prijatelna_cena`); důvod uveď i uživateli v tabulce doporučení.

Blokaci webu (pro všechny poptávky) navrhuj jen u webů, které nesedí trvale: jiný jazyk nebo země, opakovaně netematické, podezřelý profil. Odmítnutí vrátit nejde (vrátit lze jen odloženou nabídku), proto u nejistých nabídek doporuč raději Odložit. Blokace ruší i další otevřené nabídky webu.
