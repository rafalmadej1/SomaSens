"""Catalog of official NFZ / NIZP PZH-PIB dietary plans and therapeutic e-book diets.

Source: https://diety.nfz.gov.pl/e-booki & https://diety.nfz.gov.pl/plany-zywieniowe
"""

from typing import Dict, List, Optional, TypedDict


class DietPlanDefinition(TypedDict):
    id: str
    name: str
    category: str
    summary: str
    rules: List[str]
    prompt_rules: str
    source_url: str


NFZ_EBOOKS_URL = "https://diety.nfz.gov.pl/e-booki"
NFZ_PLANS_URL = "https://diety.nfz.gov.pl/plany-zywieniowe"


NFZ_DIET_PLANS_LIST: List[DietPlanDefinition] = [
    # --- Plany żywieniowe DASH (diety.nfz.gov.pl/plany-zywieniowe) ---
    {
        "id": "classic",
        "name": "DASH Classic",
        "category": "plany_dash",
        "summary": "Uniwersalny, zbilansowany plan żywieniowy oparty na zasadach diety DASH wspierający codzienne zdrowie.",
        "rules": [
            "Warzywa i owoce stanowią podstawę jadłospisu (minimum 400 g dziennie, z przewagą warzyw).",
            "Wybieraj produkty pełnoziarniste (pieczywo razowe, kasze gruboziarniste, brązowy ryż, płatki owsiane).",
            "Spożywaj chudy lub półtłusty nabiał, ryby (min. 2 razy w tygodniu), drób oraz nasiona roślin strączkowych.",
            "Zastępuj tłuszcze zwierzęce tłuszczami roślinnymi (oliwa z oliwek, olej rzepakowy, orzechy, pestki).",
            "Ogranicz sól (do maks. 5 g dziennie), cukry proste, słodycze oraz żywność wysokoprzetworzoną.",
        ],
        "prompt_rules": (
            "Follow DASH Classic principles: base meals on vegetables and fruits (majority vegetables), "
            "whole grains, lean poultry, fish, legumes, low-fat dairy, and healthy plant fats (olive/rapeseed oil, nuts). "
            "Strictly limit added salt (<5g/day), simple sugars, and ultra-processed foods."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "nadwaga_i_otylosc",
        "name": "DASH Nadwaga i otyłość",
        "category": "plany_dash",
        "summary": "Plan redukcyjny oparty na diecie DASH i e-booku NFZ wspierający bezpieczne obniżenie masy ciała.",
        "rules": [
            "Utrzymuj umiarkowany deficyt energetyczny przy zachowaniu wysokiej gęstości odżywczej posiłków.",
            "Jedz regularne posiłki o stałych porach, aby ograniczyć podjadanie między posiłkami.",
            "Połowę talerza wypełniaj niskokalorycznymi warzywami bogatymi w błonnik zwiększający sytość.",
            "Zadbaj o odpowiednią podaż chudego białka (drób, ryby, jaja, chudy nabiał, strączki) chroniącego masę mięśniową.",
            "Wyeliminuj słodkie napoje, słodycze, słone przekąski i smażenie w głębokim tłuszczu; pij głównie wodę.",
        ],
        "prompt_rules": (
            "Follow NFZ Overweight & Obesity (DASH) principles: maintain a moderate calorie deficit with high nutrient density, "
            "fill half the plate with low-calorie high-fiber vegetables for satiety, include lean protein in every meal to preserve muscle mass, "
            "avoid deep frying, sugary drinks, sweets, and calorie-dense snacks."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "wege",
        "name": "DASH Wege",
        "category": "plany_dash",
        "summary": "Roślinny plan wegetariański oparty na diecie DASH bez mięsa i ryb.",
        "rules": [
            "Wyeliminuj mięso oraz ryby; bazuj na białku roślinnym (soczewica, ciecierzyca, fasola, soja, tofu) oraz nabiale i jajach.",
            "Łącz nasiona roślin strączkowych z produktami zbożowymi pełnoziarnistymi dla pełnego profilu aminokwasów.",
            "Włączaj codziennie źródła kwasów omega-3 pochodzenia roślinnego (siemię lniane, nasiona chia, orzechy włoskie, olej rzepakowy).",
            "Łącz roślinne źródła żelaza z witaminą C (papryka, natka pietruszki, cytrusy) w celu poprawy wchłaniania.",
            "Ogranicz sól, cukry proste i wysokoprzetworzone zamienniki mięsa.",
        ],
        "prompt_rules": (
            "Follow DASH Vegetarian (Wege) principles: exclude all meat and fish; rely on legumes (lentils, chickpeas, beans, tofu), "
            "eggs, low-fat dairy, and whole grains for complete protein. Include plant omega-3 sources (flaxseed, walnuts, rapeseed oil) "
            "and pair plant iron sources with vitamin C-rich vegetables."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "cukrzyca",
        "name": "DASH Cukrzyca",
        "category": "plany_dash",
        "summary": "Plan z niskim indeksem i ładunkiem glikemicznym stabilizujący poziom glukozy we krwi.",
        "rules": [
            "Wybieraj węglowodany złożone o niskim indeksie glikemicznym (kasza gryczana, pęczak, chleb żytni razowy, płatki owsiane górskie).",
            "Łącz węglowodany w każdym posiłku ze źródłem białka, zdrowego tłuszczu i błonnika, aby spowolnić wzrost glikemii.",
            "Nie rozgotowuj kasz, makaronów i warzyw — przygotowuj je al dente.",
            "Wyeliminuj cukier dodany, miód, soki owocowe, słodycze oraz produkty z białej oczyszczonej mąki.",
            "Owoce o niższym IG (jagodowe, jabłka, grejpfruty) spożywaj w umiarkowanych porcjach w towarzystwie białka lub orzechów.",
        ],
        "prompt_rules": (
            "Follow DASH Diabetes principles: strictly use low-glycemic-index complex carbohydrates (buckwheat, barley, whole rye, oats) cooked al dente, "
            "always pair carbs with lean protein, healthy fats, and fiber to stabilize blood glucose. Exclude added sugar, honey, fruit juices, "
            "sweets, and refined white flour."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "hashimoto",
        "name": "DASH Hashimoto",
        "category": "plany_dash",
        "summary": "Dieta o działaniu przeciwzapalnym wspierająca pracę tarczycy w chorobie Hashimoto.",
        "rules": [
            "Stawiaj na żywność o wysokim potencjale przeciwzapalnym: warzywa, owoce jagodowe, tłuste ryby morskie, oliwę z oliwek i orzechy.",
            "Zapewnij pełnowartościowe białko w każdym posiłku oraz źródła selenu, cynku, żelaza i witaminy D.",
            "Ogranicz cukry proste, tłuszcze trans, tłuszcze nasycone oraz żywność wysokoprzetworzoną.",
            "Warzywa krzyżowe (brokuły, kapusta, kalafior) poddawaj obróbce termicznej bez przykrycia, aby zmniejszyć ilość goitrogenów.",
            "Unikaj bezpodstawnych eliminacji (np. glutenu czy nabiału), chyba że współistnieje celiakia lub nietolerancja laktozy.",
        ],
        "prompt_rules": (
            "Follow DASH Hashimoto principles: emphasize anti-inflammatory foods (colorful vegetables, berries, fatty sea fish, olive oil, nuts), "
            "adequate complete protein, selenium, zinc, and iron sources. Cook cruciferous vegetables thoroughly. "
            "Limit simple sugars, saturated/trans fats, and ultra-processed foods."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "depresja",
        "name": "DASH Depresja",
        "category": "plany_dash",
        "summary": "Plan wspierający układ nerwowy, mikrobiotę jelitową i równowagę neuroprzekaźników.",
        "rules": [
            "Włączaj regularnie źródła kwasów omega-3 (tłuste ryby morskie: łosoś, makrela, śledź; siemię lniane, orzechy włoskie).",
            "Dbaj o produkty bogate w kwas foliowy, witaminy z grupy B, magnez i cynk (zielone warzywa liściaste, pełne ziarna, strączki, pestki).",
            "Wspieraj oś jelito-mózg poprzez błonnik pokarmowy oraz produkty fermentowane (kefir, jogurt naturalny, kiszonki).",
            "Zapewnij źródła tryptofanu (drób, jaja, nabiał, pestki dyni, banany, owies) wspierające syntezę serotoniny.",
            "Ogranicz cukry proste, żywność wysokoprzetworzoną i nadmiar kofeiny powodujące wahania energii.",
        ],
        "prompt_rules": (
            "Follow DASH Depression support principles: prioritize omega-3 rich foods (fatty fish, walnuts, flaxseed), "
            "folate, B vitamins, magnesium, zinc, tryptophan sources (poultry, eggs, oats, pumpkin seeds), and fermented foods/fiber "
            "for gut-brain axis support. Limit simple sugars and ultra-processed foods."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "zaparcia",
        "name": "DASH Zaparcia",
        "category": "plany_dash",
        "summary": "Dieta bogatoresztkowa pobudzająca perystaltykę jelit i wspierająca regularne wypróżnienia.",
        "rules": [
            "Zwiększ stopniowo podaż błonnika pokarmowego (30–40 g dziennie) z warzyw, owoców ze skórką, pełnych ziaren, otrąb i strączków.",
            "Włączaj produkty wspierające pracę jelit: suszone śliwki, siemię lniane, płatki owsiane, kasze gruboziarniste.",
            "Dodawaj do jadłospisu fermentowane produkty mleczne (kefir, maślanka, jogurt naturalny) i kiszonki.",
            "Pij co najmniej 2–2,5 litra płynów dziennie (głównie wody), co jest niezbędne przy wysokiej podaży błonnika.",
            "Ogranicz produkty działające zapierająco: białe pieczywo, biały ryż, słodycze, czekoladę i żywność fast-food.",
        ],
        "prompt_rules": (
            "Follow DASH Constipation (high-fiber) principles: provide high dietary fiber from vegetables, whole fruits, "
            "coarse groats, oats, whole-grain bread, flaxseed, prunes, legumes, and fermented dairy (kefir, natural yogurt). "
            "Recommend high water intake and avoid refined white flour, white rice, and sweets."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "nadcisnienie",
        "name": "DASH Nadciśnienie tętnicze",
        "category": "plany_dash",
        "summary": "Klasyczna dieta DASH i zalecenia NIZP PZH-PIB obniżające ciśnienie tętnicze krwi.",
        "rules": [
            "Rygorystycznie ogranicz sód (sól kuchenna poniżej 5 g dziennie); zastępuj sól świeżymi i suszonymi ziołami.",
            "Zwiększ podaż potasu, magnezu i wapnia poprzez warzywa (pomidory, szpinak, buraki), owoce, strączki, orzechy i chudy nabiał.",
            "Unikaj wędlin wysokoprzetworzonych, serów topionych, konserw, dań gotowych i słonych przekąsek.",
            "Wybieraj tłuszcze roślinne bogate w nienasycone kwasy tłuszczowe oraz ryby morskie zamiast czerwonego mięsa.",
            "Ogranicz kofeinę w nadmiarze oraz całkowicie ogranicz alkohol.",
        ],
        "prompt_rules": (
            "Follow NFZ Hypertension (DASH) principles: strictly restrict sodium/salt (<5g/day), season with herbs and spices instead of salt, "
            "maximize potassium, magnesium, and calcium via vegetables, fruits, legumes, unsalted nuts, and low-fat dairy. "
            "Avoid processed meats, canned/ready meals, and salty snacks."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "senior",
        "name": "DASH Senior",
        "category": "plany_dash",
        "summary": "Plan dostosowany do potrzeb osób starszych, wspierający mięśnie, kości i komfort trawienny.",
        "rules": [
            "Zapewnij podwyższoną podaż pełnowartościowego, łatwo przyswajalnego białka w każdym posiłku (profilaktyka sarkopenii).",
            "Dbaj o regularne źródła wapnia i witaminy D (fermentowany nabiał, ryby morskie, jaja) dla zdrowia kości.",
            "Stosuj delikatne techniki kulinarne (gotowanie, duszenie bez obsmażania, pieczenie w rękawie) ułatwiające trawienie.",
            "Regularnie nawadniaj organizm nawet przy osłabionym uczuciu pragnienia.",
            "Ogranicz sól, cukry proste i ciężkostrawne potrawy smażone.",
        ],
        "prompt_rules": (
            "Follow DASH Senior principles: provide high-quality, easily digestible protein in every meal to prevent sarcopenia, "
            "ensure calcium and vitamin D sources (fermented dairy, fish, eggs), use gentle cooking methods (steaming, boiling, stewing), "
            "and limit salt, simple sugars, and heavy fried dishes."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "rodzina",
        "name": "DASH Rodzina",
        "category": "plany_dash",
        "summary": "Zbilansowany plan ułatwiający przygotowanie wspólnych, zdrowych posiłków dla całej rodziny.",
        "rules": [
            "Komponuj proste, różnorodne posiłki z ogólnodostępnych produktów odpowiednich dla dorosłych i dzieci powyżej 7. roku życia.",
            "Włączaj warzywa i owoce do każdego posiłku w atrakcyjnej, różnorodnej formie.",
            "Bazuj na pełnych ziarnach, chudym mięsie, rybach, jajach, nabiale i nasionach roślin strączkowych.",
            "Ogranicz słodycze, słone przekąski i dosładzane napoje na rzecz zdrowych zamienników (owoce, orzechy, woda).",
            "Stosuj umiarkowane doprawianie ziołami i minimalną ilość soli.",
        ],
        "prompt_rules": (
            "Follow DASH Family principles: create approachable, balanced meals using everyday ingredients suitable for the whole family, "
            "with vegetables/fruits in every meal, whole grains, lean proteins, mild herb seasoning, low salt, and no sugary snacks."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "pcos",
        "name": "DASH PCOS",
        "category": "plany_dash",
        "summary": "Plan o niskim indeksie glikemicznym i działaniu przeciwzapalnym wspierający równowagę hormonalną w PCOS.",
        "rules": [
            "Wybieraj produkty o niskim indeksie i ładunku glikemicznym poprawiające wrażliwość insulinową.",
            "Każdy posiłek bilansuj białkiem, zdrowymi tłuszczami (oliwa, awokado, orzechy, ryby) i błonnikiem.",
            "Włączaj produkty o działaniu przeciwzapalnym: owoce jagodowe, zielone warzywa, tłuste ryby morskie, kurkumę i imbir.",
            "Ogranicz cukry proste, białe pieczywo, słodycze oraz tłuszcze nasycone i trans.",
            "Wprowadź regularne posiłki wspierające stabilny poziom glukozy i insuliny przez cały dzień.",
        ],
        "prompt_rules": (
            "Follow DASH PCOS principles: use low-GI complex carbohydrates paired with protein, anti-inflammatory healthy fats "
            "(olive oil, fatty fish, nuts, avocado), and fiber to improve insulin sensitivity. "
            "Strictly limit added sugars, refined flour, and saturated/trans fats."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "osteoporoza",
        "name": "DASH Osteoporoza",
        "category": "plany_dash",
        "summary": "Plan wzmacniający układ kostny bogaty w wapń, witaminę D, białko i magnez.",
        "rules": [
            "Zapewnij wysoką podaż wapnia w diecie (jogurt naturalny, kefir, sery twarogowe, napoje roślinne wzbogacane w wapń, jarmuż, mak, sezam).",
            "Włączaj źródła witaminy D (tłuste ryby morskie, jaja) oraz białka wspierającego strukturę kości.",
            "Ogranicz nadmiar sodu (soli), kofeiny oraz fosforanów (napoje typu cola, żywność przetworzona), które nasilają utratę wapnia.",
            "Dbaj o odpowiednią podaż witaminy K i magnezu (zielone warzywa liściaste, orzechy, pełne ziarna).",
            "Unikaj alkoholu i bardzo restrykcyjnych diet niedoborowych.",
        ],
        "prompt_rules": (
            "Follow DASH Osteoporosis principles: prioritize calcium-rich foods (natural yogurt, kefir, cottage cheese, kale, sesame, fortified products), "
            "vitamin D sources (fatty fish, eggs), adequate protein, magnesium, and vitamin K. Limit sodium, excess caffeine, and processed phosphate-rich foods."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "dna_moczanowa",
        "name": "DASH Dna moczanowa",
        "category": "plany_dash",
        "summary": "Plan ubogopurynowy oparty na e-booku NFZ i NIZP PZH-PIB obniżający stężenie kwasu moczowego.",
        "rules": [
            "Wyeliminuj produkty bogate w puryny: podroby, mocne wywary mięsne, owoce morza, sardynki, śledzie, szproty oraz dziczyznę.",
            "Ogranicz mięso czerwone i drób do małych porcji; bazuj na chudym nabiale, jajach i roślinnych źródłach białka.",
            "Wyeliminuj alkohol (szczególnie piwo) oraz napoje i słodycze słodzone fruktozą i syropem glukozowo-fruktozowym.",
            "Spożywaj dużo warzyw, owoców bogatych w witaminę C (np. wiśnie, porzeczki, papryka) oraz produkty pełnoziarniste.",
            "Pij duże ilości wody (minimum 2–3 litry dziennie), aby wspomagać wydalanie kwasu moczowego.",
        ],
        "prompt_rules": (
            "Follow NFZ Gout (low-purine DASH) principles: strictly exclude organ meats, rich meat broths, shellfish, sardines, herring, and alcohol. "
            "Keep meat portions very small; rely on low-fat dairy, eggs, whole grains, vegetables, and vitamin C-rich fruits (e.g. cherries, peppers). "
            "Eliminate high-fructose syrups and sugary drinks, and emphasize high water intake."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "kamica_zolciowa",
        "name": "DASH Kamica żółciowa",
        "category": "plany_dash",
        "summary": "Plan oszczędzający drogi żółciowe z ograniczeniem tłuszczów nasyconych i potraw smażonych.",
        "rules": [
            "Jedz regularnie mniejsze objętościowo posiłki, unikając długich przerw i przejadania się.",
            "Znacznie ogranicz tłuszcze nasycone, tłuste mięsa, wędliny, pełnotłusty nabiał, śmietanę i potrawy smażone.",
            "Stosuj gotowanie w wodzie, na parze, duszenie bez obsmażania i pieczenie w folii/rękawie.",
            "Wprowadzaj niewielkie ilości łatwostrawnych tłuszczów roślinnych na zimno (np. łyżeczka oliwy lub oleju rzepakowego).",
            "Unikaj produktów silnie wzdymających (kapusta, groch, cebula surowa), ostrych przypraw i słodyczy z dużą ilością tłuszczu.",
        ],
        "prompt_rules": (
            "Follow DASH Gallstones principles: provide regular, smaller meals with low saturated fat; strictly avoid frying, "
            "fatty meats, heavy cream, and rich pastries. Use steaming, boiling, or baking without added fat, add only small amounts of cold plant oil, "
            "and avoid heavily bloating or very spicy foods."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "nadczynnosc_tarczycy",
        "name": "DASH Nadczynność tarczycy",
        "category": "plany_dash",
        "summary": "Plan odżywczy uzupełniający zwiększone zapotrzebowanie na białko, energię i antyoksydanty.",
        "rules": [
            "Zwiększ podaż pełnowartościowego białka (drób, jaja, nabiał, strączki) w celu ochrony tkanki mięśniowej przy przyspieszonym metabolizmie.",
            "Włączaj bogactwo antyoksydantów (witaminy C, E, beta-karoten) z kolorowych warzyw i owoców.",
            "Zadbaj o odpowiednią podaż wapnia i witaminy D (nabiał, wzbogacane produkty, jaja) wspierających gęstość kości.",
            "Ogranicz kofeinę (kawa, napoje energetyczne, mocna herbata) i ostre przyprawy nasilające kołatanie serca i nerwowość.",
            "Unikaj nadmiaru jodu z suplementów i alg morskich, jeśli lekarz zalecił jego kontrolę.",
        ],
        "prompt_rules": (
            "Follow DASH Hyperthyroidism principles: provide increased high-quality protein to counter accelerated metabolism, "
            "abundant antioxidants from colorful vegetables and fruits, and adequate calcium/vitamin D. "
            "Avoid caffeine, stimulants, very spicy seasonings, and iodine-heavy seaweed/kelp."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "odpornosc",
        "name": "DASH Odporność",
        "category": "plany_dash",
        "summary": "Plan wzmacniający układ immunologiczny bogaty w witaminy, polifenole i prebiotyki.",
        "rules": [
            "Spożywaj różnorodne warzywa i owoce bogate w witaminę C, beta-karoten i polifenole (papryka, cytrusy, natka, owoce jagodowe, czosnek, cebula).",
            "Włączaj regularnie tłuste ryby morskie, orzechy i oleje roślinne jako źródła kwasów omega-3 i witaminy D.",
            "Wspieraj mikrobiotę jelitową produktami fermentowanymi (kefir, jogurt, kiszonki) oraz błonnikiem.",
            "Zadbaj o źródła cynku i selenu (pestki dyni, orzechy brazylijskie, pełne ziarna, jaja, strączki).",
            "Ogranicz cukier rafinowany, tłuszcze trans i żywność wysokoprzetworzoną osłabiającą odpowiedź odpornościową.",
        ],
        "prompt_rules": (
            "Follow DASH Immunity principles: maximize vitamin C, beta-carotene, polyphenols (berries, peppers, citrus, garlic, ginger), "
            "omega-3 fatty acids, zinc, selenium, and probiotic/fermented foods (kefir, natural yogurt, fermented vegetables). "
            "Limit refined sugar and ultra-processed foods."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "sport",
        "name": "DASH Sport",
        "category": "plany_dash",
        "summary": "Plan dla osób aktywnych fizycznie wspierający wydolność, uzupełnianie glikogenu i regenerację.",
        "rules": [
            "Zapewnij pełnowartościowe białko w każdym posiłku wspierające regenerację i odbudowę mięśni.",
            "Dostarczaj węglowodany złożone (kasze, ryż, makaron pełnoziarnisty, płatki owsiane, pieczywo razowe) jako główne paliwo treningowe.",
            "Włączaj produkty przeciwzapalne bogate w antyoksydanty i kwasy omega-3 przyspieszające regenerację powysiłkową.",
            "Dbaj o elektrolity (potas, magnez, sód w dopasowanej ilości) oraz odpowiednie nawodnienie przed, w trakcie i po wysiłku.",
            "Unikaj ciężkostrawnych, tłustych potraw bezpośrednio przed treningiem.",
        ],
        "prompt_rules": (
            "Follow DASH Sport principles: include complete protein in every meal for muscle recovery, "
            "complex carbohydrates (oats, rice, groats, whole-grain pasta) to replenish glycogen, anti-inflammatory omega-3s and antioxidants, "
            "and electrolyte-rich vegetables/fruits. Avoid heavy fried foods."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    {
        "id": "celiakia",
        "name": "DASH Celiakia (Dieta bezglutenowa)",
        "category": "plany_dash",
        "summary": "Ścisła dieta bezglutenowa oparta na zasadach DASH oraz e-booku NFZ dla osób z celiakią.",
        "rules": [
            "Bezwzględnie wyeliminuj gluten: pszenicę (w tym orkisz), żyto, jęczmień oraz zwykły owies (dopuszczalny tylko certyfikowany owies bezglutenowy).",
            "Bazuj na produktach naturalnie bezglutenowych: ryż, kasza gryczana, kasza jaglana, komosa ryżowa, amarantus, kukurydza, ziemniaki.",
            "Uważaj na ukryte źródła glutenu w sosach, przyprawach, wędlinach i produktach przetworzonych.",
            "Wybieraj nieprzetworzone warzywa, owoce, mięso, ryby, jaja, nabiał naturalny i strączki.",
            "Zadbaj o odpowiednią podaż błonnika, żelaza, wapnia i witamin z grupy B z pełnowartościowych zbóż bezglutenowych.",
        ],
        "prompt_rules": (
            "Follow strict NFZ Celiac / Gluten-Free DASH principles: 100% exclude wheat, spelt, rye, barley, and uncertified oats. "
            "Use naturally gluten-free grains (rice, buckwheat, millet, quinoa, corn, potatoes) alongside fresh vegetables, fruits, "
            "unprocessed lean proteins, eggs, legumes, and natural dairy. Avoid hidden gluten in sauces or processed meats."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "ekspres",
        "name": "DASH Ekspres",
        "category": "plany_dash",
        "summary": "Szybki plan żywieniowy z prostymi przepisami dla zabieganych, bez kompromisów w jakości odżywczej.",
        "rules": [
            "Przygotowuj szybkie, nieskomplikowane posiłki (krótki czas obróbki i minimalna liczba składników).",
            "Wykorzystuj pełnowartościowe produkty gotowe do szybkiego użycia (np. mrożone warzywa, kasze, płatki owsiane, jogurt naturalny, jajka, tuńczyk, strączki z puszki/słoika bez cukru).",
            "Zachowaj podstawowe zasady DASH: warzywa w każdym posiłku, pełne ziarna, chude białko i zdrowe tłuszcze roślinne.",
            "Ogranicz sól, cukier dodany oraz dania typu fast-food i gotowe sosy pełne konserwantów.",
        ],
        "prompt_rules": (
            "Follow DASH Express principles: design very quick, minimal-prep meals with short cooking times and simple ingredient lists "
            "while maintaining DASH quality (vegetables, whole grains, lean protein, healthy plant fats, low salt, no added sugar)."
        ),
        "source_url": NFZ_PLANS_URL,
    },
    # --- Diety terapeutyczne z e-booków NFZ / NIZP PZH-PIB (diety.nfz.gov.pl/e-booki) ---
    {
        "id": "lekkostrawna",
        "name": "Dieta lekkostrawna (E-book NFZ)",
        "category": "ebooki_kliniczne",
        "summary": "Dieta łatwostrawna z e-booka NFZ i NIZP PZH-PIB odciążająca przewód pokarmowy w dolegliwościach trawiennych.",
        "rules": [
            "Ogranicz błonnik nierozpuszczalny: wybieraj jasne pieczywo pszenne/czerstwe, drobne kasze (manna, kuskus, jaglana), biały ryż oraz obrane, gotowane warzywa i owoce.",
            "Stosuj wyłącznie łagodne techniki kulinarne: gotowanie w wodzie, na parze, duszenie bez obsmażania i pieczenie w rękawie; całkowicie wyeliminuj smażenie.",
            "Wybieraj chude mięso (indyk, kurczak bez skóry), chude ryby (dorsz, mintaj, pstrąg), jaja na miękko i chudy/półtłusty nabiał.",
            "Unikaj warzyw wzdymających (kapusta, cebula, czosnek, strączki), ostrych przypraw, tłustych sosów, mocnej kawy i napojów gazowanych.",
            "Jedz regularnie mniejsze, umiarkowane temperaturowo posiłki i dokładnie przeżuwaj pokarm.",
        ],
        "prompt_rules": (
            "Follow NFZ Easily Digestible (Dieta lekkostrawna) e-book principles: limit insoluble fiber (use refined/light grains like white rice, "
            "fine groats, peeled cooked vegetables/fruits), use only boiling, steaming, or baking without fat (NO frying), "
            "choose lean poultry, lean white fish, soft-cooked eggs, and mild herbs. Exclude bloating foods (cabbage, onion, garlic, legumes), "
            "spicy seasonings, fatty sauces, and heavy foods."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "zaburzenia_lipidowe",
        "name": "Dieta w zaburzeniach lipidowych (E-book NFZ)",
        "category": "ebooki_kliniczne",
        "summary": "Zalecenia NFZ i NIZP PZH-PIB obniżające cholesterol LDL i trójglicerydy.",
        "rules": [
            "Zredukuj nasycone kwasy tłuszczowe (tłuste mięsa, masło, smalec, pełnotłusty nabiał, olej kokosowy i palmowy) oraz całkowicie wyeliminuj tłuszcze trans.",
            "Zastępuj tłuszcze zwierzęce jednonienasyconymi i wielonienasyconymi tłuszczami roślinnymi (oliwa, olej rzepakowy, orzechy, nasiona) oraz tłustymi rybami morskimi.",
            "Zwiększ spożycie błonnika rozpuszczalnego (płatki owsiane, jęczmień, nasiona roślin strączkowych, jabłka, siemię lniane) wiążącego cholesterol.",
            "Ogranicz cukry proste, słodycze, białą mąkę i alkohol — szczególnie istotne przy podwyższonych trójglicerydach.",
            "Włączaj codziennie warzywa, owoce oraz naturalne źródła fitosteroli roślinnych.",
        ],
        "prompt_rules": (
            "Follow NFZ Dyslipidemia (Dieta w zaburzeniach lipidowych) e-book principles: strictly minimize saturated fats "
            "(no butter, lard, fatty red meat, coconut/palm oil) and trans fats; prioritize soluble fiber (oats, barley, legumes, apples, flaxseed), "
            "unsaturated plant fats (olive/rapeseed oil, nuts), fatty sea fish, and vegetables. Limit simple sugars and refined carbs."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "refluks",
        "name": "Dieta w chorobie refluksowej przełyku / GERD (E-book NFZ)",
        "category": "ebooki_kliniczne",
        "summary": "Zalecenia z e-booka NFZ „Gdy dokucza zgaga…” łagodzące objawy refluksu żołądkowo-przełykowego.",
        "rules": [
            "Spożywaj mniejsze objętościowo, regularne posiłki, aby nie przepełniać żołądka; ostatni posiłek jedz 2–3 godziny przed snem.",
            "Unikaj produktów obniżających napięcie dolnego zwieracza przełyku i drażniących śluzówkę: cytrusy, pomidory i przetwory pomidorowe, czekolada, mięta, kawa, alkohol.",
            "Wyeliminuj potrawy tłuste, smażone, bardzo ostre, kwaśne oraz napoje gazowane.",
            "Wybieraj łagodne techniki przygotowania (gotowanie, parowanie, pieczenie bez tłuszczu) i delikatne zioła (bazylia, oregano, koperek, majeranek).",
            "Stawiaj na chude białko, płatki owsiane, delikatne warzywa (marchew, cukinia, brokuł, dynia) i niegazowaną wodę.",
        ],
        "prompt_rules": (
            "Follow NFZ Reflux / GERD e-book principles: design smaller, gentle meals; strictly avoid trigger foods including citrus fruits, "
            "tomatoes/tomato sauces, chocolate, mint, coffee, spicy seasonings, carbonated drinks, and fatty or fried foods. "
            "Use gentle cooking methods, lean proteins, oats, and mild non-acidic vegetables (zucchini, carrot, pumpkin)."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "ibs",
        "name": "Dieta w zespole jelita nadwrażliwego / IBS (E-book NFZ)",
        "category": "ebooki_kliniczne",
        "summary": "Zalecenia z e-booka NFZ i NIZP PZH-PIB wspierające komfort jelit w zespole jelita nadwrażliwego.",
        "rules": [
            "Jedz regularne, spokojne posiłki o umiarkowanej objętości; unikaj pomijania posiłków i długich przerw.",
            "Ogranicz produkty często nasilające objawy IBS (tzw. wysoko-FODMAP): cebula, czosnek, duże porcje strączków, jabłka, gruszki, produkty z syropem fruktozowym i poliolami.",
            "Wybieraj łagodne źródła błonnika rozpuszczalnego (płatki owsiane, siemię lniane, banany, marchew, cukinia) zamiast ostrych otrąb pszennych.",
            "Ogranicz tłuste i smażone dania, ostre przyprawy, nadmiar kofeiny, napoje gazowane i alkohol.",
            "W razie nietolerancji laktozy wybieraj produkty mleczne bez laktozy lub napoje roślinne.",
        ],
        "prompt_rules": (
            "Follow NFZ Irritable Bowel Syndrome (IBS) e-book principles: create regular, moderate-portion meals rich in gentle soluble fiber "
            "(oats, carrots, zucchini, rice, bananas, flaxseed) while avoiding common high-FODMAP triggers (onion, garlic, large legume servings, "
            "apples, pears, polyols, high-fructose sweeteners), fried/fatty foods, spicy spices, and excess caffeine."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "stluszczenie_watroby",
        "name": "Dieta w chorobie stłuszczeniowej wątroby (E-book NFZ)",
        "category": "ebooki_kliniczne",
        "summary": "Zalecenia NFZ i NIZP PZH-PIB wspierające regenerację wątroby w niealkoholowej stłuszczeniowej chorobie wątroby.",
        "rules": [
            "Wyeliminuj cukry proste, słodycze, soki owocowe i napoje z syropem glukozowo-fruktozowym (główny czynnik stłuszczenia wątroby).",
            "Stosuj model śródziemnomorsko-DASH: dużo warzyw, produkty pełnoziarniste, oliwa z oliwek, orzechy, ryby morskie i chude białko.",
            "Ogranicz tłuszcze nasycone (czerwone mięso, wędliny, masło), potrawy smażone i żywność wysokoprzetworzoną.",
            "Całkowicie unikaj alkoholu oraz dąż do stopniowej normalizacji masy ciała.",
            "Włączaj produkty bogate w antyoksydanty i błonnik (warzywa liściaste, owoce jagodowe, strączki, pełne ziarna).",
        ],
        "prompt_rules": (
            "Follow NFZ Fatty Liver Disease (MASLD/NAFLD) e-book principles: strictly eliminate simple sugars, fruit juices, sweets, "
            "high-fructose syrups, and alcohol. Follow a Mediterranean-DASH pattern with abundant vegetables, whole grains, olive oil, nuts, "
            "fatty sea fish, legumes, and lean protein while limiting saturated fats and avoiding fried foods."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
    {
        "id": "profilaktyka_nowotworow",
        "name": "Dietoprofilaktyka nowotworów (E-book NFZ)",
        "category": "ebooki_kliniczne",
        "summary": "Zalecenia NFZ i NIZP PZH-PIB „Zdrowie na pierwszym miejscu!” wspierające profilaktykę onkologiczną.",
        "rules": [
            "Bazuj na diecie bogatej w warzywa, owoce, pełne ziarna i nasiona roślin strączkowych (minimum 30 g błonnika dziennie).",
            "Ogranicz czerwone mięso (poniżej 350–500 g tygodniowo) i wyeliminuj mięso przetworzone (wędliny, parówki, bekon).",
            "Unikaj przypalania, wędzenia i smażenia w wysokich temperaturach; wybieraj gotowanie, parowanie i delikatne duszenie.",
            "Włączaj produkty bogate w antyoksydanty i związki bioaktywne (warzywa krzyżowe, owoce jagodowe, pomidory, czosnek, zielona herbata, zioła).",
            "Ogranicz cukry dodane, słodkie napoje, sól oraz unikaj alkoholu.",
        ],
        "prompt_rules": (
            "Follow NFZ Cancer Prevention (Dietoprofilaktyka nowotworów) e-book principles: prioritize plant-forward meals rich in fiber "
            "(vegetables, cruciferous greens, berries, legumes, whole grains), strictly exclude processed meats and minimize red meat, "
            "avoid charring/deep frying (use steaming, boiling, gentle stewing), and limit added sugars and salt."
        ),
        "source_url": NFZ_EBOOKS_URL,
    },
]

NFZ_DIET_PLANS: Dict[str, DietPlanDefinition] = {
    plan["id"]: plan for plan in NFZ_DIET_PLANS_LIST
}


def get_diet_plan_definition(plan_id: Optional[str]) -> Optional[DietPlanDefinition]:
    if not plan_id:
        return None
    return NFZ_DIET_PLANS.get(plan_id)
