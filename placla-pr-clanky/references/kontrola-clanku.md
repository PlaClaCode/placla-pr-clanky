# Jak má vypadat dobrý PR článek a jak ho zkontrolovat před schválením

Slouží dvěma situacím: příprava vlastního textu (druh Pouze publikace, nebo podklad pro blogera) a kontrola dodaného článku před proplacením.

Měřitelné body kontrolního seznamu (dostupnost, doména, délka, odkazy, kotvy, zápis značky) kontroluje deterministicky `scripts/kontrola_clanku.py`; pokud můžeš spouštět skripty, začni jím a jeho nálezy převezmi. Tento soubor pokrývá zbytek: obsah, strukturu a posouzení, co je a co není důvod k připomínce.

## Obsah

1. Co dělá PR článek užitečným pro čtenáře, vyhledávače i AI
2. Struktura článku
3. Značka, odkazy a kotvy
4. Formáty, které stárnou pomalu
5. Vlastní text pro druh Pouze publikace
6. Kontrolní seznam před schválením
7. Šablona připomínky blogerovi
8. Co není důvod k připomínce

## 1. Co dělá PR článek užitečným pro čtenáře, vyhledávače i AI

1. Redakční tón: článek informuje a radí, nekřičí reklamou. Nejdřív problém čtenáře a jeho řešení, firma jako součást řešení, ne jako hlavní hrdina.
2. Konkrétnost: čísla, ceny s datem, kroky, kritéria, příklady z praxe. Právě konkrétní věty se citují lidmi i AI asistenty; vágní marketingové fráze ne.
3. Struktura: výstižný titulek s tématem, perex s odpovědí na hlavní otázku, mezititulky (H2, H3) jako otázky nebo kroky, krátké odstavce, seznamy tam, kde jde o kroky nebo kritéria.
4. Důvěryhodnost: jmenovaný autor nebo zdroj čísel, datum, odkaz na důvěryhodný nekomerční zdroj tam, kde se hodí.
5. Bez superlativů a bez slibů výsledků. "Nejlepší na trhu" snižuje důvěru a u regulovaných oborů může být protiprávní.

## 2. Struktura článku

1. Titulek: téma a užitek, do 70 znaků, bez značky (značka patří do textu, ne do titulku, pokud nejde o představení produktu nebo tiskovou zprávu).
2. Perex: 2 až 3 věty s přímou odpovědí nebo s tím, co čtenář zjistí.
3. Tělo: 3 až 6 částí s mezititulky. U návodu kroky, u srovnání kritéria, u ceny položky a rozpětí, u varování chyby a jak se jim vyhnout.
4. Část se značkou: v první třetině textu v přirozeném kontextu (číslo z praxe, příklad, zkušenost), v závěru doporučení s odkazem.
5. Závěr: shrnutí a doporučení, případně otázka pro čtenáře.

Délka: nejméně objednaný rozsah (1 NS = 1 800 znaků). Standardní kvalitní článek má 1,5 až 2 NS, tedy 2 700 až 3 600 znaků.

## 3. Značka, odkazy a kotvy

1. Název značky pište vždy stejně (velikost písmen, mezery, diakritika). Konzistentní zápis napříč weby pomáhá vyhledávačům i AI rozpoznat značku jako jednu entitu.
2. Značku uveďte 2 až 3krát v textu, ne v každém odstavci.
3. Jeden až tři odkazy. Hlavní odkaz vysoko v těle textu, v kontextu věty, ne v patičce, v biu autora ani v samostatném řádku "více na".
4. Kotvy střídejte: značková (název firmy), obecná ("na tomto webu"), klíčová ("rekonstrukce bytového jádra"). Ne v každém článku stejná přesná kotva.
5. Cílová URL musí odpovídat kotvě i kontextu; odkaz na kategorii z věty o kategorii, na hlavní stránku z věty o firmě.
6. Placené odkazy bývají označené rel="sponsored" nebo rel="nofollow". Není to důvod k připomínce a není to selhání článku: hodnota je v tématu, zmínce, provozu a důvěryhodnosti webu.

## 4. Formáty, které stárnou pomalu

Článek zůstává na webu nejméně dva roky. Pro trvalou viditelnost volte formáty se stabilním jádrem: průvodce výběrem, srovnání kritérií, checklist, přehled nákladů s uvedeným rokem, lokální průvodce, odpověď na stálou otázku zákazníků. Datumově vázané formáty (tisková zpráva, trendy, akce) mají smysl u cíle návštěvníci a konverze nebo u novinek, ale rychle ztrácejí hodnotu. Ceny a statistiky uvádějte s rokem, po dvou letech téma obnovte novým článkem.

## 5. Vlastní text pro druh Pouze publikace

1. Pro každý web unikátní text. Stejný text na více webech vyhledávač sloučí do jedné verze a ostatní vyfiltruje; signály se roztříští. Přepsat úvod nestačí, změňte úhel, příklady a strukturu.
2. Přizpůsobte text publiku webu (oslovení, příklady, rubrika), bloger ho umísťuje beze změn.
3. Dodejte titulek, perex, tělo s mezititulky, návrh obrázků s licencí (v příloze) a přesný zápis odkazů (kotva a URL).
4. Pokud text vznikl s pomocí AI, nechte ho upravit člověkem: doplňte fakta, vlastní zkušenost a zdroje, odstraňte obecné fráze. Evropský AI Act od srpna 2026 vyžaduje označení AI generovaného obsahu zveřejněného pro informování veřejnosti; text podstatně upravený člověkem se posuzuje jinak než plně generovaný. Rozhodnutí o označení je na inzerentovi a webu.
5. Dodržte minimální délku 1 800 znaků a pravidla oboru (zdravotní tvrzení, spotřebitelské právo).

## 6. Kontrolní seznam před schválením

Projdi body v tomto pořadí. U každého uveď "v pořádku" nebo co konkrétně chybí.

1. Umístění: článek je na doméně objednaného webu, na vlastní unikátní URL, je veřejně přístupný a dohledatelný z hlavní stránky nebo ze sekce, na kterou hlavní stránka odkazuje (smluvní povinnost blogera).
2. Rozsah: délka odpovídá objednaným NS (1 NS = 1 800 znaků; počítej text článku bez menu a patičky).
3. Zadání: článek odpovídá útvaru ze zadání (návod, srovnání, případová studie), tónu a obsahovým bodům ze zadání. Klíčová slova jsou v textu přirozeně.
4. Odkazy: počet a cílové URL odpovídají poptávce nebo kotvám z přijetí nabídky, kotvy jsou správně (u volby "bez skloňování" přesně), odkazy fungují (200, bez přesměrování na jinou URL), odkaz je v těle textu.
5. Značka: zápis názvu je přesný, značka se objevuje tam, kde měla, není zmíněna konkurence, kterou uživatel vyloučil.
6. Fakta: čísla, ceny a tvrzení odpovídají zadání a profilu inzerenta; nic nepravdivého, žádné sliby výsledků, žádná regulovaná tvrzení navíc.
7. Originalita: text není zkopírovaný (formulář nabízí odkaz na kontrolu originality), obrázky nejsou zjevně kradené.
8. Kvalita: čitelnost, mezititulky, bez hrubých chyb, bez cizích odkazů a bannerů vložených do článku.
9. Termín: dodáno kdy, lhůta 4 dnů na schválení nebo připomínku končí kdy (potom článek přechází k rozhodčímu).

Verdikt:
1. Vše v pořádku nebo drobnosti, které cíli neškodí: doporučit Proplatit a poté ohodnotit.
2. Konkrétní nedostatek, který lze opravit (špatná URL, chybějící kotva, chybějící část ze zadání, kratší text, faktická chyba): doporučit Připomínku s textem ze šablony.
3. Zásadní rozpor (jiné téma, jiný web, kopírovaný text): Připomínka s jasným požadavkem na přepsání; pokud bloger nereaguje nebo se nedohodnete, věc jde do řešení sporů, kde provozovatel může objednávku stornovat s vrácením ceny.
4. Článek už proplacený, který do dvou let zmizel nebo se změnil: otevřít u obchodu připomínku (tzv. problém); bloger je povinen napravit; když to neudělá, služba ho vyzve k vrácení odměny a po jejím vrácení vrací cenu článku inzerentovi.

## 7. Šablona připomínky blogerovi

Stručně a věcně, s konkrétními body. Bloger má dostat seznam, který může odpracovat bez dohadování. Bez pozdravu a rozloučení (přidává je systém), bez cen a bez kontaktů; služba PlaCla takový text jinak vrátí s nálezy.

```
Před schválením prosím o tyto úpravy:
1. Odkaz v druhém odstavci vede na hlavní stránku, má vést na [URL] s kotvou "[kotva]".
2. Chybí část o [obsahový bod ze zadání], prosím doplnit alespoň jeden odstavec.
3. Název značky prosím psát jako "[přesný zápis]".
Po úpravě článek rovnou schválím.
```

Odpověď blogera přijde do stejného vlákna; reaguj v něm (v konektoru nástroj `odpovez_na_reklamaci`), ne běžnou zprávou. Když se nedohodnete, lze věc předat k rozhodnutí obsluze PlaCly; je to vážný krok s písemným zdůvodněním a jen po výslovném souhlasu uživatele.

## 8. Co není důvod k připomínce

1. Označení článku jako komerční sdělení, inzerce nebo PR článek (u větších médií je to zákonná povinnost).
2. Atribut sponsored nebo nofollow u odkazu.
3. Styl webu, který odpovídá jeho běžným článkům (délka mezititulků, obrázky webu), pokud neodporuje zadání.
4. Mírně jiný titulek, pokud zachovává téma a klíčové slovo.
5. Drobné stylistické odlišnosti; termín 4 dnů běží a spor kvůli maličkostem zdržuje obě strany.
