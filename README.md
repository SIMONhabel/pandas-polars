# Analýza fyzikálních dat – výkon solárního panelu

**Autor:** [Šimon Habel]

## Úloha 1 – Načtení a první analýza
* **Počet řádků a sloupců:** Původní dataset měl `[...]` řádků a `[...]` sloupců.
* **Problematické sloupce:** Pomocí funkce `info()` jsem zjistil, že některé číselné hodnoty měly typ `object` (text), protože obsahovaly překlepy nebo nesmyslné znaky. Dále byly problémy s formátem času (`timestamp`).

## Úloha 2 – Čištění dat
Během čištění dat jsem narazil na tyto typy chyb:
1. **Nesmyslné úhly:** Hodnoty nad 90° nebo záporné úhly nedávají při tomto experimentu fyzikální smysl. Byly odstraněny.
2. **Záporné veličiny:** Záporné napětí či výkon byly smazány (pravděpodobně chyba senzoru nebo špatné zapojení).
3. **Překlepy:** Hodnoty jako "suny" byly přepsány na "sunny". Odstranil jsem také přebytečné mezery.
*Data byla očištěna od chybějících hodnot (`NaN`) a duplicit. Výsledný čistý dataset má `[...]` řádků.*

## Úloha 3 – Vytvoření nových veličin
Vytvořil jsem sloupec `power_calc = voltage_v * current_a`.
* **Jsou hodnoty stejné?** Hodnoty nejsou vždy na 100 % identické s naměřeným `power_w`. 
* **Proč?** Fyzikálně sice platí P = U * I, ale v praxi hraje roli přesnost a zaokrouhlování měřicích přístrojů. Mírné odchylky jsou způsobeny šumem senzorů.

## Úloha 4 – Vliv úhlu
* **Jak úhel ovlivňuje výkon?** Z analýzy vyplývá, že nejvyšší výkon je dosahován při úhlu `[...]` stupňů.
* **Fyzikální smysl:** Ano, dává to smysl. Výkon solárního panelu je nejvyšší, když sluneční paprsky dopadají kolmo na jeho plochu (vliv Lambertova kosinova zákona).

## Úloha 5 – Vliv intenzity světla
* **Závislost:** Korelace mezi `light_intensity_lux` a `power_w` vyšla `[...]` (blízko k 1).
* **Lineární?** Závislost je velmi silná a v ideálních podmínkách by měla být lineární (více fotonů = větší fotoelektrický jev). V extrémních hodnotách se však panel může saturovat nebo zahřívat, čímž se linearita mírně naruší.

## Úloha 6 – Porovnání prostředí
* **Kde panel funguje lépe?** Výkon venku na slunci (`outdoor`) byl průměrně `[...]` W, zatímco uvnitř pod lampami (`indoor`) pouze `[...]` W.
* **Proč?** Sluneční záření má mnohem vyšší intenzitu a pokrývá širší spektrum vlnových délek než běžná učebnová žárovka nebo zářivka, což vede k většímu zisku energie.

## Úloha 7 – Nejlepší podmínky
Nejvyšší zaznamenaný výkon byl `[...]` W. Došlo k němu při nastavení:
* Prostředí: `[...]`
* Úhel: `[...]`°
* **Optimalizace experimentu:** Příště bychom mohli k panelu přidat zrcadla pro koncentraci světla nebo použít systém sledování slunce (tracker), který by udržoval úhel neustále kolmý ke zdroji světla.

## Úloha 8 – Detekce anomálií
* Byla detekována měření s extrémním výkonem/luxy. 
* **Vysvětlení:** V některých případech mohlo jít o momentální odlesk slunce od okna budovy nebo krátkodobé osvícení silným laserem/bleskem (pokud to zkoušel student). Pokud se hodnota vymyká fyzikálním možnostem panelu, jedná se o selhání měřidla.

## Úloha 9 – Vlastní analýza
* **Otázka:** Jak ovlivňuje teplota panelu jeho výkon?
* **Postup:** Pomocí `pd.qcut()` jsem rozdělil hodnoty teploty do tří košů (nízká, střední, vysoká) a srovnal průměrný výkon přes `groupby()`.
* **Závěr:** Zjistil jsem, že `[doplň podle výsledku - obvykle u solárních panelů se stoupající teplotou klesá účinnost a tím i výkon]`.



# Analýza fyzikálních dat – výkon solárního panelu (Polars)



## Úloha 1 – Načtení a první analýza
* Dataset byl načten do Polars DataFrame. Původně obsahoval `[...]` řádků a `[...]` sloupců.
* **Problematické sloupce:** Pomocí funkce `schema` jsem zjistil, že některé číselné hodnoty měly typ `Utf8` (text), protože obsahovaly překlepy nebo mezery. Sloupec `timestamp` byl také načten jako běžný řetězec.

## Úloha 2 – Čištění dat (Postup)
K čištění jsem využil Polars expression pipeline (`filter`, `with_columns`):
1. **Přetypování:** Textové sloupce jsem pomocí `.cast(pl.Float64, strict=False)` převedl na čísla.
2. **Odstranění nesmyslů:** Filtroval jsem data tak, aby úhel byl v intervalu 0 až 90° a fyzikální veličiny nebyly záporné (což by indikovalo chybu senzoru).
3. **Chybějící data a duplicity:** Byly odstraněny pomocí `.drop_nulls()` a `.unique()`.
4. **Texty:** Pomocí `.str.strip_chars()`, `.str.to_lowercase()` a `.str.replace()` jsem opravil překlepy ("suny" na "sunny").
*Našel jsem chyby způsobené lidským faktorem (překlepy v textu) i chyby přístrojů (záporné hodnoty, nesmyslné úhly).*

## Úloha 3 – Vytvoření nových veličin
Vytvořil jsem nový sloupec `power_calc` s využitím vzorce:
$P = U \cdot I$
* **Jsou hodnoty stejné?** Nejsou zcela identické. Mírné odchylky vznikají kvůli toleranci a přesnosti senzorů a zaokrouhlování během měření.

## Úloha 4 – Vliv úhlu
* Pomocí `.group_by("angle_deg")` jsem zjistil, že průměrný výkon je nejvyšší při úhlu `[...]`°.
* **Fyzikální smysl:** Dává to smysl. Účinnost panelu se řídí Lambertovým kosinovým zákonem – výkon je maximální, když paprsky dopadají kolmo na plochu panelu.

## Úloha 5 – Vliv intenzity světla
* **Závislost:** Korelace mezi intenzitou světla (`light_intensity_lux`) a výkonem (`power_w`) vyšla `[...]`. 
* Znamená to velmi silnou přímou úměru. Fotoelektrický jev je závislý na množství dopadajících fotonů.

## Úloha 6 – Porovnání prostředí
* Z analýzy `.group_by("environment")` vyplývá, že výkon venku (`outdoor`) je průměrně `[...]` W, zatímco uvnitř (`indoor`) jen `[...]` W.
* **Proč?** Slunce poskytuje řádově vyšší světelný tok a širší spektrum záření než umělé osvětlení v učebně.

## Úloha 7 – Nejlepší podmínky
Nejvyššího výkonu `[...]` W bylo dosaženo při těchto podmínkách:
* Prostředí: `[...]`
* Počasí: `[...]`
* Úhel: `[...]`°

## Úloha 8 – Detekce anomálií
* Byla detekována měření s výkonem vyšším než `[...]` W.
* **Vysvětlení:** Může jít o chvilkovou chybu senzoru (špička v napětí), nebo vzácný fyzikální jev (např. odraz slunce od nedalekého okna, který lokálně extrémně zvýšil intenzitu osvětlení).

## Úloha 9 – Vlastní analýza
* **Otázka:** Který panel vykazuje nejvyšší efektivitu ve stabilních venkovních podmínkách (na slunci)?
* **Postup:** Využil jsem pipeline `df.filter(outdoor & sunny).group_by(panel_id).agg(mean)`. Zjistil jsem tak, že nejlépe funguje panel `[...]`. Odchylky mohou být způsobeny výrobními tolerancemi jednotlivých kusů.