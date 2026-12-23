# PR články přes službu PlaCla: návod pro začátečníky

Tento soubor je pro vás, člověka. Soubor SKILL.md a složka references jsou pro vašeho AI asistenta. Nemusíte je číst, ale můžete.

## Co je to "skill" a k čemu je

Skill je návod, který dáte svému AI asistentovi (například Claude), aby uměl něco, co sám neumí. Tento skill ho naučí pracovat se službou PlaCla: pomůže vám vymyslet, o čem má být článek, napíše za vás zadání pro redakci webu, poradí, které z nabídek webů přijmout, zkontroluje dodaný článek, než za něj zaplatíte, a řekne vám, jak poznat, zda články fungují.

Nemusíte rozumět SEO, marketingu ani technice. Asistent vás provede krok za krokem, ptá se po jedné věci a vysvětluje pojmy, jak přicházejí. Když něčemu nerozumíte, řekněte mu to, vysvětlí to jinak.

## Co je služba PlaCla (jednou větou)

Služba PlaCla je český systém, ve kterém si firma objedná článek o svém tématu na cizím webu (blogu nebo magazínu). Vy zadáte, o čem má článek být a kolik za něj nabízíte, weby se vám samy ozvou s nabídkami, vy vyberete, web článek napíše a zveřejní a vy ho po kontrole zaplatíte z kreditu. Článek zůstane na webu nejméně dva roky. Smysl: aby se o vaší firmě psalo tam, kde ji hledají lidé i AI asistenti jako ChatGPT.

## Co asistent s tímto skillem umí

1. Najít témata článků v otázkách, které vám kladou zákazníci.
2. Připravit hotové texty do formuláře poptávky ve službě PlaCla, stačí zkopírovat.
3. Vyhodnotit nabídky webů a doporučit, které přijmout a které ne.
4. Zkontrolovat dodaný článek podle kontrolního seznamu a napsat případnou připomínku pro redakci webu.
5. Naplánovat, kolik článků a jak často, a jak poznat výsledky.
6. Pokud si připojíte konektor PlaCla (níže), umí to většinu udělat přímo za vás, vždy až po vašem souhlasu.

## Co asistent nikdy neudělá bez vašeho výslovného souhlasu

Založit nebo zveřejnit poptávku, přijmout nabídku webu (tím se z vašeho kreditu blokují peníze), zaplatit za článek (to je nevratné), odmítnout nabídku, zablokovat web, poslat reklamaci, dobít kredit. U každé takové akce vám nejdřív napíše, co přesně se stane a za kolik, a počká na vaše "ano". Souhlas platí vždy jen pro jednu akci.

## Co potřebujete

1. Účet ve službě PlaCla. Registrace na placla.cz je zdarma a k ničemu nezavazuje. Zvolte "Jsem inzerent". Asistent vám s registrací poradí, když se zeptáte.
2. Přístup k AI asistentovi. Nejjednodušší je Claude na claude.ai (v prohlížeči nebo v aplikaci pro počítač a telefon). Skill funguje i v jiných asistentech, které umí načíst soubor s návodem (viz níže).
3. Asi 15 minut na první nastavení.

## Jak skill nahrát do Claude

Claude na claude.ai nebo v aplikaci Claude (skilly jsou dostupné v placených tarifech Claude; v bezplatné verzi nahrání skillu nenajdete):
1. Přihlaste se na claude.ai. Vlevo dole klikněte na své jméno nebo iniciály a otevřete Nastavení (Settings).
2. V části Možnosti (Capabilities) zapněte "Code execution and file creation" (spouštění kódu a tvorba souborů). Bez toho skilly nefungují.
3. Otevřete část Přizpůsobit (Customize) a v ní Skills. Klikněte na nahrání skillu a vyberte stažený soubor placla-pr-clanky.zip. Skill se objeví v seznamu; zkontrolujte, že je zapnutý.
4. Používáte-li Claude v týmové nebo firemní verzi, může skilly spravovat správce vaší organizace. Požádejte ho o nahrání.

Názvy položek v nastavení se mohou podle verze aplikace mírně lišit. Aktuální postup najdete v nápovědě Anthropic na support.claude.com (článek "Use skills in Claude").

Claude Code (nástroj pro technicky zdatnější uživatele): rozbalte složku placla-pr-clanky do složky ~/.claude/skills/ (skill pro vás všude) nebo do složky .claude/skills/ uvnitř projektu (skill jen pro tento projekt).

Jiní AI asistenti: formát skillu je otevřený standard (Agent Skills) a některé další nástroje ho umí načíst stejným způsobem. Pokud váš asistent skilly nepodporuje, vložte obsah souboru SKILL.md jako pokyny do projektu nebo vlastního asistenta a přiložte soubory ze složky references jako podklady.

## Jak připojit službu PlaCla k asistentovi (konektor)

Konektor je spojení mezi asistentem a vaším účtem ve službě PlaCla. Díky němu asistent vidí vaše poptávky a nabídky a může za vás, po vašem souhlasu, provádět kroky přímo, bez kopírování. Připojení není nutné, skill funguje i bez něj (pak klikáte ve službě PlaCla sami a asistent připravuje texty a doporučení). Jeden konektor je vždy spojený s jedním účtem PlaCly; agentura, která vede klienty na oddělených účtech, buď připojí konektor pro každého klienta zvlášť, nebo pro ně pracuje bez konektoru. Asistent vám před každou akcí řekne, pod kterým účtem pracuje.

Postup v Claude (claude.ai i aplikace):
1. V Nastavení otevřete Konektory (Connectors) a zvolte přidat vlastní konektor (Add custom connector).
2. Do adresy zadejte: https://api.placla.cz/mcp
3. Otevře se stránka služby PlaCla. Přihlaste se svým účtem inzerenta a klikněte Povolit. Tím dáváte asistentovi oprávnění pracovat s vaším účtem. Nic se nikam nekopíruje.
4. Hotovo. V novém rozhovoru se asistenta zeptejte: "Vidíš můj účet ve službě PlaCla?" Měl by odpovědět jménem účtu a stavem kreditu.

Co povolení znamená: asistent má stejné možnosti jako vy na webu, včetně utrácení kreditu. Proto si každou platbu nechá výslovně schválit. Pokud chcete, aby asistent mohl jen číst (nic neobjednávat ani neplatit), zvolte při povolení omezené oprávnění jen pro čtení, pokud ho stránka nabízí.

Odpojení: ve službě PlaCla v Nastavení účtu, sekce API klíče, smažte klíč pojmenovaný podle vašeho asistenta. Tím spojení okamžitě zaniká.

Pro programátory: stejný konektor jde přidat i do Claude Code příkazem uvedeným na https://api.placla.cz/docs/mcp.html, s API klíčem z nastavení účtu. API klíč je jako heslo: nikomu ho neposílejte a neukládejte ho do sdílených souborů.

## Jak s asistentem začít

Napište mu například: "Chci začít s PR články přes službu PlaCla. Nikdy jsem to nedělal, proveď mě od začátku."

Asistent se vás zeptá na několik věcí (co děláte, kdo jsou vaši zákazníci, na co se vás ptají, kam mají články odkazovat, jaký je hlavní cíl) a pak navrhne první kroky. Odpovídejte vlastními slovy, nemusíte nic formulovat "správně". Při prvním použití vám nabídne vyplnění krátkého profilu firmy. Na claude.ai vám ho vypíše hotový; vložte ho do pokynů Projektu (Projects), nebo ho příště zkopírujte na začátek rozhovoru, jinak se asistent bude ptát znovu. V Claude Code si ho asistent uloží do souboru sám.

## Jak to celé probíhá

1. Poptávka. Asistent s vámi připraví zadání článku: téma, na jakou stránku má odkazovat, jaká slova jsou důležitá, jaký typ článku (návod, srovnání, rady), kolik nabízíte za normostranu (1 normostrana je 1 800 znaků, doporučená cena je 800 Kč). Poptávku vložíte do formuláře na placla.cz, nebo ji přes konektor založí asistent po vašem souhlasu.
2. Kredit. Poptávka se rozjede, jakmile máte na účtu dostatečný kredit (nejméně 1 500 Kč bez DPH, platí se převodem nebo kartou). Kredit se z účtu odečítá až po tom, co článek schválíte.
3. Nabídky. Weby, které mají o článek zájem, vám pošlou nabídky. U každé vidíte název a adresu webu, cenu, návštěvnost a známku kvality (PlaClaRank a úroveň webu Zlatý, Stříbrný, Bronzový, Neprošel sítem). Asistent vám pomůže vybrat: nejdřív kvalitu, potom zda web píše o vašem tématu pro vaše zákazníky. Přijetím nabídky se cena z kreditu zablokuje.
4. Článek. Web má 3 dny na napsání a zveřejnění. Pak máte 4 dny na kontrolu. Asistent článek projde a řekne, zda je vše v pořádku, nebo co má web opravit.
5. Výsledky. Články působí postupně a dlouhodobě. Asistent vám poradí, co sledovat podle cíle (pozice ve vyhledávači, zmínky o značce, návštěvníci) a kdy je čas přidat další články.

## Když něco nefunguje

1. Asistent hlásí chybu s kódem ve tvaru PC-XXXXXX: opište kód a napište na info@placla.cz, podpora podle něj chybu najde.
2. Podpora služby PlaCla: chat v administraci, e-mail info@placla.cz, telefon 606 120 081, denně 6 až 20 h.
3. Problém s Claude (nahrání skillu, konektor v aplikaci): nápověda Anthropic na support.claude.com.
4. Asistent si "vymýšlí" čísla nebo tvrdí něco, co ve službě nevidíte: řekněte mu to a požádejte ho, aby uvedl, odkud údaj má. Skill mu zakazuje odhadovat metriky a ceny.

## Slovníček

Pojmy, které v rozhovoru padnou (poptávka, nabídka, kredit, normostrana, kotva, cílová stránka, PlaClaRank, konektor, API klíč), vysvětluje soubor references/slovnicek.md. Asistent ho používá, když se ho na něco zeptáte.

## Verze a zpětná vazba

Verze skillu je v souboru CHANGELOG.md. Připomínky a náměty posílejte na info@placla.cz.
