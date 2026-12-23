# Zadání poptávky: šablony, typy článků, ceny a příklady

Výstup scénáře Poptávka je sada textů, které uživatel zkopíruje do polí formuláře "Přidat poptávku" (nebo které Claude pošle přes API). Pole připravuj v pořadí formuláře a bez komentářů uvnitř textu, komentáře patří mimo pole.

## Obsah

1. Pravidla pro jednotlivá pole
2. Třináct typů článku a jejich věty do zadání
3. Struktura podrobného zadání
4. Cena a rozsah podle cíle
5. Příklady zadání podle oborů
6. Zadání pro druh Pouze publikace a Napsání redakcí

## 1. Pravidla pro jednotlivá pole

Téma článku (název poptávky)
1. Bez názvu firmy, značky, produktu a bez URL. Pod tímto názvem vidí poptávku všichni blogeři ve svém seznamu poptávek.
2. Formuluj jako téma pro čtenáře, ideálně jako budoucí titulek nebo otázku: "Kolik stojí kuchyň na míru v roce 2026", "Jak vybrat účetní pro s.r.o.".
3. Stručně (doporučení do 80 znaků, služba délku neomezuje), bez superlativů.

URL webu nebo služby
1. Cílová stránka podle cíle: pro SEO odkazy a konverze konkrétní podstránka (služba, produkt, kategorie, kvalitní článek), pro zmínky o značce může být hlavní stránka.
2. Stránka musí existovat, být indexovatelná a připravená (obsah, kontakt, interní prolinkování).

Klíčová slova
1. Tři až pět slov nebo spojení oddělených čárkou. První je hlavní.
2. Volte informační dotazy s dlouhým ocasem, na které se dá napsat užitečný článek, ne "koupit X".
3. Pokud má uživatel data z Marketing Mineru, Collabimu nebo Search Console, použijte je; jinak vycházejte z otázek zákazníků a našeptávačů a označte, že hledanost není ověřená.

Práce s odkazy (ve formuláři oddíl Detailní zadání odkazů a klíčových slov)
1. Doporučená volba pro většinu poptávek: klíčová slova se skloňováním (Bloger může klíčová slova libovolně skloňovat). Přirozený text, kotva zapadne do věty.
2. Přesná klíčová slova bez skloňování jen tehdy, když na tom SEO strategie stojí, a pak s mírou (ne v každém článku stejná přesná kotva).
3. Doplním ke každému článku zvlášť: pro kampaně, kde každý web dostane jinou kotvu nebo jinou cílovou URL. Kotvy se pak zadávají při přijetí nabídky.
4. Na uvážení blogera: pro cíl zmínky o značce, kde záleží na značce v textu víc než na kotvě.
5. Žádné odkazy: výjimečně, například u čistě informačních článků k budování entity.
6. Páry klíčové slovo a URL (zadávají se jen u voleb přesně a se skloňováním): kotva má odpovídat obsahu cílové stránky. Střídej značkovou kotvu (název firmy), obecnou (například "více informací zde") a klíčovou. Služba počet párů neomezuje, doporučení je nejvýš tři. Kotvy a adresy patří sem, ne do textu zadání: jen z párů je bloger uvidí v zadání a služba podle nich článek zkontroluje.

Očekávání (cíl)
1. Zlepšení ve vyhledávačích (SEO, odkazy): důraz na relevanci webu, odkaz v kontextu, klíčové slovo v textu.
2. Dostat se do odpovědí AI (ChatGPT, Gemini, Perplexity): důraz na konkrétní fakta, čísla a strukturu, které se dají citovat, a na spojení značky s tématem na více důvěryhodných webech.
3. Zvýšení počtu zmínek o značce: důraz na správný zápis názvu značky několikrát v textu a na spojení značky s tématem.
4. Reálné návštěvníky a konverze: důraz na publikum webu, konkrétní nabídku a odkaz vysoko v textu.
5. Něco jiného: popište v zadání.

Podrobné zadání
1. Minimum je 250 znaků (u druhu Pouze publikace 150), doporučená délka 600 až 900 znaků. Delší zadání zvyšuje kvalitu článku, ale bloger ho musí přečíst; rozsáhlé podklady patří do přílohy. Přílohu ale bloger uvidí až po přijetí nabídky, takže vše, podle čeho se rozhoduje, zda nabídnout, musí být v zadání.
2. Struktura viz část 3.
3. Zadání je jediný filtr tematické relevance. Napište výslovně, pro jaký web a publikum je poptávka určená a pro jaký ne.

Příloha
1. Logo, fotky produktu, podklady v docx. Jeden soubor JPG, PNG nebo DOCX do 2 MB; více podkladů zabalte do docx.

Cena a rozsah
1. Viz část 4. Cena se počítá za 1 NS a násobí rozsahem. Minimum 450 Kč za NS, doporučeno 800 Kč, VIP od 1 200 Kč. Pozor na pole Vaše nabídnutá cena: po volbě rozsahu v něm formulář ukazuje celkovou cenu článku (cena za NS krát rozsah) a ručně vepsané číslo bere jako celkovou cenu. Uživateli proto vždy řekni obě čísla, cenu za NS i celkovou cenu, a do pole patří ta celková; totéž platí pro `price` v konektoru a API. U druhu Pouze publikace je cena za celý článek bez rozsahu (minimum ukáže formulář), u Napsání redakcí je pevná podle rozsahu.

## 2. Třináct typů článku a jejich věty do zadání

Typy jsou pomůcka tohoto skillu, formulář služby je nenabízí. Průvodce zadáním ve formuláři má jen tři formy (Poradit, Informovat, Porovnat) a tři možnosti, kolik místa značka v článku dostane (jen zmínka, odstavec nebo doporučení v závěru, celý článek o nás). Větu k typu vlož do textu zadání, aby bloger věděl, jaký útvar se čeká.

1. Odborný článek: "Článek pojmout jako odborný text, kde autor řeší konkrétní problematiku a radí čtenáři z pozice experta. Službu nebo produkt zapojit jako součást řešení."
2. Návod / How-to: "Článek pojmout jako praktický návod. Autor krok za krokem provede čtenáře řešením problému. Službu nebo produkt zapojit jako doporučené řešení."
3. Představení produktu: "Článek má srozumitelně představit službu nebo produkt: co nabízí, pro koho je vhodný a jaké problémy řeší. Nepsat za firmu v první osobě. Bez superlativů."
4. Rozhovor / osobní brand: "Článek ve formě rozhovoru (Q&A). Bloger připraví otázky a provede rozhovor s uvedenou osobou. Otázky by měly být zajímavé i pro čtenáře."
5. Případová studie: "Článek ve formě případové studie. Ukázat, jak služba nebo produkt vyřešil reálný problém. Uvést kontext, výsledky a přínos."
6. Průvodce výběrem: "Článek formou průvodce výběrem. Porovnat kritéria a parametry. Náš produkt je představen jako doporučená volba."
7. Výběr / žebříček: "Přehledný výběr nebo žebříček více variant na trhu. Naše služba figuruje jako jedna z doporučených možností. Tón objektivní."
8. Na co si dát pozor: "Článek upozorňuje na časté chyby, rizika nebo problémy. Naše řešení je představeno jako způsob, jak se jim vyhnout."
9. Rady a tipy: "Článek formou praktických rad a tipů, které čtenáři pomohou lépe se rozhodnout nebo dosáhnout lepšího výsledku. Tón pomáhající a konkrétní."
10. Tematický článek: "Bloger pojme téma čtenářsky poutavě. V závěru doporučí naši službu nebo produkt. Bez prázdného vychvalování."
11. Tisková zpráva: "Tisková zpráva: strukturovaný informativní text. Kdo, co, kdy, kde, proč. Objektivní tón, fakta a citace."
12. Trendy a aktuality: "Článek reaguje na aktuální trendy nebo dění v oboru. Naše značka se zapojí jako součást moderního vývoje."
13. Linkbuildingový článek: "Hlavním cílem je kvalitní zpětný odkaz z relevantního webu. Téma lze ponechat na blogerovi."

Mapování témat z otázek zákazníků na typy:
1. Cena a náklady: Odborný článek, Rady a tipy, Na co si dát pozor (skryté náklady).
2. Problémy a nevýhody: Na co si dát pozor, Návod.
3. Srovnání: Průvodce výběrem, Výběr / žebříček.
4. Recenze a zkušenosti: Případová studie, Rozhovor.
5. Nejlepší v oboru: Výběr / žebříček, Tematický článek.
6. Novinka ve firmě: Tisková zpráva, Trendy a aktuality.

Mapování cíle na typy (doporučení): pro SEO odkazy Tematický článek a Představení produktu; pro zmínky o značce Na co si dát pozor, Trendy a aktuality, Odborný článek, Rozhovor; pro návštěvníky a konverze Tematický článek, Rady a tipy, Odborný článek, Rozhovor. Pro citovatelnost v AI asistentech se osvědčují typy s konkrétními čísly a strukturou: Odborný článek, Průvodce výběrem, Na co si dát pozor, Rady a tipy.

Tóny v průvodci formuláře jsou tři: pozitivní a přívětivý, věcný a objektivní, odborný a seriózní. Pro rozhodovací témata (cena, srovnání) volte věcný nebo odborný tón; superlativy snižují důvěryhodnost u čtenářů i u AI.

## 3. Struktura podrobného zadání

Piš v tomto pořadí, každý bod jako krátký odstavec nebo řádek:

1. Cíl poptávky jednou větou (formulář ji sám nevkládá, cíl se jinak vybírá jen v poli Očekávání): například "Hlavním cílem poptávky je zlepšení pozic ve vyhledávačích prostřednictvím kvalitních zpětných odkazů." / "... aby se značka objevovala v odpovědích AI asistentů." / "... zvýšení počtu zmínek o značce a budování povědomí na internetu." / "... přivést reálné návštěvníky a získat nové zákazníky.".
2. Co má článek čtenáři dát (poradit, informovat, porovnat) a pro koho je (konkrétní čtenář: majitel bytu v paneláku, jednatel malé s.r.o., rodič školáka).
3. Typ článku (věta z části 2).
4. Tón.
5. Obsahové body: 3 až 6 konkrétních věcí, které má článek obsahovat (čísla, kroky, kritéria, otázky). Přidejte 1 až 2 fakta nebo čísla z vlastní praxe, která může bloger použít a citovat s uvedením zdroje (název firmy). Právě tyto věty se v článku stanou tím, co lidé i AI citují.
6. Značka a odkaz: jak přesně psát název značky, kde v článku se má objevit (doporučení: v první třetině textu a v závěru). Kotvy a adresy do zadání nepiš, patří do párů (viz Práce s odkazy); adresy v textu zadání služba blogerům před přijetím nabídky skrývá.
7. Pro jaký web a publikum je poptávka určená a pro jaký ne: "Vhodné pro weby o bydlení, rekonstrukcích, DIY a magazíny pro majitele nemovitostí. Nevhodné pro weby o financích, zdraví nebo obecné zpravodajství bez rubriky bydlení."
8. Čemu se vyhnout: superlativy, srovnávání s konkrétní konkurencí, sliby výsledků, regulovaná tvrzení, první osoba za firmu.
9. Praktické: fotky v příloze, doplňující otázky přes komunikaci ve službě PlaCla.

Kontrola před odevzdáním: víc než 250 znaků, žádná značka v názvu poptávky (v zadání ano), cíl odpovídá volbě Očekávání, cílová URL odpovídá kotvám.

## 4. Cena a rozsah podle cíle

Cena za NS je signál pro weby: vyšší nabídnutá cena přitahuje kvalitnější a větší weby, nižší jen menší blogy. Weby mohou nabídnout i víc.

1. Zlepšení ve vyhledávačích (SEO odkazy): rozsah 1 až 1,5 NS, cena 600 až 900 Kč za NS. Hodnota je v relevanci a odkazovém profilu webu, ne v délce textu. Pro silné weby (DA 30+, Zlatý verdikt) počítejte s nabídkami nad 1 000 Kč.
2. Zvýšení počtu zmínek o značce a Dostat se do odpovědí AI: rozsah 1,5 až 2 NS, cena 700 až 1 000 Kč za NS. Delší, konkrétní a strukturovaný text se lépe cituje; důležitý je počet různých webů, takže raději více článků za střední cenu než jeden drahý.
3. Reálné návštěvníky a konverze: rozsah 1,5 až 3 NS, cena 800 až 1 200 Kč za NS. Platíte za publikum; weby s reálnou návštěvností mají vyšší ceny. Zvažte VIP, pokud cílíte na konkrétní typ média.
4. Test první kampaně: 3 až 5 článků, doporučená cena 800 Kč za NS, rozsah 1,5 NS, tedy zhruba 1 200 Kč za článek plus rezerva 20 % na vyšší nabídky.

Formulář nabízí rozsah 1, 1,5, 2, 3 nebo 5 NS. Rozsah 3 a 5 NS zadávejte jen s jasným důvodem (rozsáhlý průvodce, rozhovor). Minimální délka 1 800 znaků je smluvní, bloger ji musí dodržet.

## 5. Příklady zadání podle oborů

Každý příklad je hotový obsah polí. Přizpůsob značku, URL a čísla podle profilu inzerenta.

### Rekonstrukce (cíl: zmínky o značce)

Téma článku: Rekonstrukce bytového jádra: 5 chyb, které stojí desítky tisíc navíc
URL: https://www.priklad.cz/rekonstrukce-bytoveho-jadra
Klíčová slova: rekonstrukce bytového jádra, cena rekonstrukce jádra, zděné jádro, chyby při rekonstrukci
Práce s odkazy: klíčová slova se skloňováním; pár "rekonstrukce bytového jádra" a URL výše
Očekávání: Zvýšení počtu zmínek o značce
Podrobné zadání: Hlavním cílem poptávky je zvýšení počtu zmínek o značce a budování povědomí na internetu. Článek má poradit majitelům panelákových bytů, kteří plánují rekonstrukci jádra a bojí se, že je to bude stát víc, než čekají. Článek upozorňuje na časté chyby, rizika nebo problémy. Naše řešení je představeno jako způsob, jak se jim vyhnout. Tón věcný a objektivní. Obsah: pět konkrétních chyb (podcenění statiky a revizí, špatné pořadí prací, levné odpady a rozvody, chybějící rezerva v rozpočtu, výběr firmy podle nejnižší ceny), u každé odhad, kolik stojí náprava. Číslo z naší praxe k citaci: průměrná rekonstrukce jádra v panelovém bytě stojí u nás 180 až 260 tisíc Kč včetně materiálu (zdroj: Priklad Rekonstrukce, data z 2025). Název značky pište "Priklad Rekonstrukce", uveďte ho v první třetině textu u čísla z praxe a v závěru s odkazem. Vhodné pro weby o bydlení, rekonstrukcích, DIY a magazíny pro majitele bytů. Nevhodné pro weby bez rubriky bydlení. Vyhnout se superlativům, srovnání s konkrétními firmami a slibům termínů. Fotky z realizací v příloze.
Cena: 800 Kč za NS, rozsah 1,5 NS

### Účetnictví pro s.r.o. (cíl: SEO odkazy)

Téma článku: Kolik stojí vedení účetnictví pro s.r.o. a co ovlivňuje cenu
URL: https://www.priklad.cz/ucetnictvi-pro-sro
Klíčová slova: účetnictví pro s.r.o., cena vedení účetnictví, externí účetní, účetní kancelář
Práce s odkazy: klíčová slova se skloňováním; pár "účetnictví pro s.r.o." a URL výše
Očekávání: Zlepšení ve vyhledávačích (SEO odkazy)
Podrobné zadání: Hlavním cílem poptávky je zlepšení pozic ve vyhledávačích prostřednictvím kvalitních zpětných odkazů. Článek má poradit jednatelům malých s.r.o., kteří poprvé vybírají účetní. Článek pojmout jako odborný text, kde autor řeší konkrétní problematiku a radí čtenáři z pozice experta. Službu zapojit jako součást řešení. Tón odborný a seriózní. Obsah: z čeho se skládá cena (počet dokladů, mzdy, DPH, závěrka), typické cenové rozpětí pro s.r.o. do 10 zaměstnanců (3 500 až 9 000 Kč měsíčně, zdroj: Priklad Účetní), rozdíl interní účetní a externí kancelář, tři otázky, které položit před podpisem smlouvy. Odkaz s kotvou v části o externí kanceláři, přirozeně ve větě. Vhodné pro weby o podnikání, financích a pro magazíny pro živnostníky a firmy. Nevhodné pro lifestylové a zábavní weby. Bez superlativů a bez slibů úspory daní.
Cena: 700 Kč za NS, rozsah 1,5 NS

### E-shop (cíl: návštěvníci a konverze)

Téma článku: Jak vybrat robotický vysavač podle velikosti bytu a rozpočtu
URL: https://www.priklad.cz/roboticke-vysavace
Klíčová slova: jak vybrat robotický vysavač, robotický vysavač do 10 000 Kč, robotický vysavač s mopem
Práce s odkazy: klíčová slova se skloňováním; páry "robotický vysavač" a URL kategorie, "Priklad" a hlavní stránka
Očekávání: Reálné návštěvníky a konverze
Podrobné zadání: Hlavním cílem poptávky je přivést reálné návštěvníky a získat nové zákazníky. Článek má porovnat možnosti pro čtenáře, který řeší úklid v bytě 50 až 90 m2 a rozhoduje se podle rozpočtu. Článek formou průvodce výběrem. Porovnat kritéria a parametry. Náš e-shop je představen jako doporučená volba. Tón pozitivní a přívětivý. Obsah: čtyři kritéria (výdrž baterie, navigace, mopování, hlučnost), tři cenová pásma s tím, co v každém dostanete, checklist před nákupem. Odkaz na kategorii v první třetině textu u pásma do 10 000 Kč. Kód PRIKLAD10 se slevou 10 % může bloger uvést v závěru. Vhodné pro weby o bydlení, technice a rodinné magazíny. Nevhodné pro B2B a odborné weby mimo domácnost. Bez srovnávání konkrétních konkurenčních e-shopů.
Cena: 900 Kč za NS, rozsah 2 NS

### Zdraví, dentální hygiena (cíl: zmínky o značce)

Téma článku: Dentální hygiena: kolik stojí, jak často chodit a co je v ceně
Klíčová slova: dentální hygiena cena, jak často na dentální hygienu, dentální hygienistka
Očekávání: Zvýšení počtu zmínek o značce
Poznámka k zadání: u zdravotních témat vždy do "čemu se vyhnout" doplnit zákaz léčebných slibů a tvrzení o účincích, která nejsou podložená; uvádět ceny jako orientační a s datem.

## 6. Zadání pro druh Pouze publikace a Napsání redakcí

Pouze publikace: zadání (min. 150 znaků) říká blogerovi, o čem článek je, jaké má publikum, do jaké rubriky patří, kolik má znaků a kolik odkazů, a co se od webu čeká (umístění beze změn, obrázky přiložené). Text článku připrav podle `references/kontrola-clanku.md`, nejlépe pro každý web unikátní. Formulář nabízí dvě cesty: Unikátní pro každý web (text se vkládá až při přijetí každé nabídky), nebo Jeden pro jeden nebo víc webů (text se vloží už k poptávce, do editoru nebo jako dokument DOCX i s fotkami, a u každé objednávky ho lze ještě upravit).

Napsání redakcí: stejná struktura zadání jako u druhu Standard, navíc kde bude článek publikován (redakce tomu přizpůsobí styl) a v jakém formátu text potřebujete.
