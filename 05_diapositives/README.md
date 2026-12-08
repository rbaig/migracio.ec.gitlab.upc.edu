# Diapositives de classe d'EC

Les diapositives de teoria i problemes de la primavera del 2026-2027, en Quarto revealjs. Es fan a la branca `contingut/diapositives` (`13_contrib.qmd §Diapositives`, [D-128](../24_specs/registre_de_decisions.md#d-128)). El repartiment per sessions (quins apartats i quins problemes va a cada sessió) és un document de fora del repositori, el pla de sessions del 5-12-2026.

## Base dels materials

| Materials | Base |
| :--- | :--- |
| A1–A3 (teoria dels temes 1–3) | **`27011d2`**, l'última versió d'abans de la reescriptura de novembre del 2026, amb les esmenes d'errors i les millores que `main` hi ha fet després, fins a **`530d904`** (D-128). No hi entren les retallades de contingut, les reordenacions ni les figures passades a text |
| A4–A9 | `main` a **`530d904`** |
| Problemes i solucions (`02_problemes/`, `03_solucions/`) | `main` a **`530d904`**, amb P2 i S2 en l'ordre de les classes (M4) i les solucions de M5. Les diapositives citen cada problema per l'identificador (`exr-…`), no pel número |
| Figures | Les del llibre. Les de `27011d2` que el llibre ja no fa servir són a `22_figs_originals/conservats/` |

Quan la branca incorpori un `main` més nou (`git merge main`), aquesta taula s'actualitza en el mateix commit. La fusió de `1f9608c` no canvia cap material (només `13_contrib.qmd`, el registre de decisions i el `TODO.md`): la base continua essent `530d904`.

### A2 (sessions 3–6): què s'ha agafat de `main`

Decisió de l'usuari (2026-12-06): les diapositives de l'A2 parteixen de `27011d2` sense incorporar-hi cap millora de `main` fins que s'analitzin a fons els canvis dels revisors de T1–T3 (la figura `A1_abstraccio_capes.svg` va resultar conceptualment errònia). L'anàlisi és l'informe del 2026-12-07 (`TODO.md`, entrada «Revisió de T1–T3»), i l'inventari de les millores de l'A2 de `main` (`530d904`, la reescriptura de `4241bef`, `6aa1c8c` i `7360ce3`) que podien entrar a les diapositives es va fer a partir del seu §6 (el que la reescriptura fa bé), sense els errors del §3. L'usuari va confirmar les recomanacions (2026-12-08): I1–I18 entren; I19–I22, no. Als apartats de les sessions 3–6 no hi ha cap error de `27011d2` que `main` esmeni. Les dues afirmacions de RARS que la reescriptura canvia, comprovades a RARS 1.6: `.byte 0101` dona `0x41` (octal) i `.byte 'E'` dona `0x45`. El punt d'entrada dels programes és el de `27011d2`, sense etiqueta, fins que la reunió del 9-12-2026 decideixi la D-127 i la D-25.

Les figures de l'A2 de `27011d2` que són generades (`../auto_figs/`: els formats d'instrucció, `compendi_registres__registre_light.svg` i `A2_instruccio_tipus_*`, i la memòria i l'ordre dels bytes, `A2_memoria_creix_avall__*`, `A2_big_endian__*` i `A2_little_endian__*`) demanen haver renderitzat el llibre abans (`make`). El llibre de `main` ja no les fa servir, però `24_specs/registres.toml` i `24_specs/memoria.toml` encara les defineixen: si mai se'n retiren, les diapositives les perden. `A2_acces_vector.svg` és a `22_figs_originals/conservats/`.

| # | Incorporat | On (diapositiva) |
| :-- | :--- | :--- |
| I1 | La codificació de `sw s7, 8(s8)` pas a pas (`0x017C2423`) | S5, Exemple: la codificació de `sw s7, 8(s8)` |
| I2 | `mv` com a motivació de les pseudoinstruccions | S4, Pseudoinstruccions: `mv` (nota) |
| I3 | La comprovació de l'ajust de `li` (`0x11224000 - 0x800`) | S4, `li`: l'ajust quan el bit 11 és 1 |
| I4 | El valor d'una variable sense valor inicial: zero (global) o indeterminat (local) | S4, Visibilitat i durada |
| I5 | El mapa de memòria byte a byte de les declaracions globals, amb el `.align 3` de `27011d2` | S4, Exemple: el contingut de la memòria (prescindible) |
| I6 | `.space` no alinea, i l'exemple `char a; int v[100]` (`.align 2` salta 3 bytes) | S6, Reserva de memòria; Exemple: un vector alineat |
| I7 | `lh` i `lb` repliquen el bit 15 o el bit 7 | S5, Enters de mitja paraula o byte |
| I8 | L'assignació entre punters de tipus diferents fa avisar el compilador | S5, Assignació i inicialització de punters (nota) |
| I9 | Un punter local i un de global (`la t0, v+32`; `la`, `la` i `sw`) | S5, Exemple: un punter local i un de global (prescindible) |
| I10 | L'escalat amb `char`, `int` i `long long` (+3 → 3, 12 i 24 bytes) | S5, Exemple: l'escalat segons el tipus |
| I11 | La inicialització parcial (`vec3`), la dimensió omesa (`vec4`) i el mapa amb farciment | S6, Exemple: inicialització parcial i farciment (prescindible) |
| I12 | L'accés amb un índex variable, `vec[i] = 10` | S6, Exemple: accés amb un índex variable |
| I13 | `p = vec`, `p[8] = 0` i `*vec = 0`, amb l'assemblador | S6, Punters i vectors: tres conseqüències |
| I14, I15 | Les propietats de l'ASCII (ordre alfabètic, ±32, + `'0'`) i el `char` com a enter de 8 bits; el bit 5, en nota (operacions bit a bit, S7) | S6, Propietats de la codificació ASCII |
| I16 | La cadena `"Cap"` a memòria (67, 97, 112, 0) | S6, Cadenes de caràcters |
| I17 | El recorregut d'una cadena fins al `'\0'`, sense l'etiqueta `main:` | S6, Exemple: recorregut d'una cadena de caràcters |
| I18 | Les tres instruccions de sortida de l'esquelet (`ecall`, T9) | S4, Esquelet mínim d'un programa (nota) |

Els programes nous (I5, I6, I9, I11 i I17) són comprovats a RARS 1.6; el `la t0, v+32` d'I9, amb el `la` + `addi` del laboratori.

| No incorporat | Per què |
| :--- | :--- |
| I19: «A EC, el caràcter `'\n'` es tradueix per un únic salt de línia (codi `0x0A`)» | És un criteri nou: s'ha de decidir amb la revisió de T1–T3 (`TODO.md`, entrada «Diapositives…») |
| I20: la taula ASCII amb la columna de la notació de C | Les dues taules de `27011d2` (els rangs i les seqüències d'escapada) ja ho cobreixen |
| I21: l'ordre dels bytes dibuixat amb text | Les figures de `27011d2` diuen més |
| I22: el recompte «7 contra 6 instruccions al cos del bucle» | El «5 → 4 instruccions de control» de `27011d2` enllaça amb les optimitzacions del T4 |
| Els errors de l'informe §3: `.dword` alineat a 8, `char` sense signe atribuït a l'ABI, la taula de registres sense *Saver*, el títol de `nte-instruccio-lui` | Errors |
| L'etiqueta `main:` als programes | D-127 i D-25: a la reunió del 9-12-2026 |
| Les retallades (el format del codi, els aprofundiments) i la reordenació (caràcters abans dels vectors, formats després) | D-128 |

### Sessió 1 (T1): què s'ha agafat de `main`

Comparats els apartats de la sessió 1 (capes i interfícies; cicle de vida del programa). Cap error de `27011d2` esmenat després (comprovat també `add a0, a0, a1` = `0x00B50533` i `ret` = `jalr zero, 0(ra)`).

| Incorporat | On (diapositiva) |
| :--- | :--- |
| «Les excepcions i les interrupcions» entre el que defineix l'ISA, i «què, no com» | L'ISA com a interfície |
| «Cada nivell fa servir els serveis del nivell inferior i en proporciona al superior» | Nivells d'abstracció: el programari |
| El codi objecte encara té parts sense resoldre, que resol l'enllaçament | El flux de generació (2/2) |
| L'objectiu de l'assignatura (`#sec-introduccio-t1`) | Estructura de Computadors (EC) |

| No incorporat | Per què |
| :--- | :--- |
| La figura `A1_abstraccio_capes.svg` | Conceptualment errònia: s'hi va arribar en redactar l'A1 (l'usuari, 2026-12-06). Revisió de D1 i dels canvis de T1–T3, en una sessió futura |
| L'apartat RISC-V al T1 | Reordenació (D-128): a `27011d2` és a l'A2 (sessió 3) |
| *bare-metal* en lloc d'«entorn autònom» | Contra `24_specs/termes.toml` |
| La retallada del preprocessament i de l'explicació de `#tip-traduccio-c-asm` | Retallada (D-128) |
| «Un executable format exclusivament per instruccions» | Inexacte: també porta dades |


### Sessió 2 (T1): què s'ha agafat de `main`

Comparat l'A1 de `27011d2` amb el de `530d904`, apartat per apartat (l'A1 no ha canviat des de `7d3984e`). A l'A1 no hi ha cap error de `27011d2` esmenat després; tot el que entra són millores:

| Incorporat | On (diapositiva) |
| :--- | :--- |
| L'exemple positiu de l'extensió de signe (`+51`), de `7360ce3` | Extensió de signe |
| El zero té una única representació en Ca2 | Enters en complement a 2 |
| L'exemple numèric de la drecera ($205 - 256 = -51$) | Ca2: interpretació |
| La fórmula del valor i l'exemple ($\pm 13$, $\pm 0$) en signe i magnitud i en Ca1 | Enters en signe i magnitud; Enters en Ca1 |
| La suma de dos enters negatius, $(-20) + (-15)$ | Suma de dos enters negatius |
| La resta amb resultat negatiu, $20 - 45$ | Resta en Ca2 |
| La regla del desbordament en la resta directa | Desbordament en la resta |
| El quart pas del cicle d'instrucció, l'escriptura del resultat (*write-back*) (decisió de l'usuari, 2026-12-06) | El cicle d'instrucció |
| El cas límit $-2^{n-1}$, d'aprofundiment a exemple (decisió de l'usuari, 2026-12-06) | Inversió de signe: el cas límit $-2^{n-1}$ |

| No incorporat | Per què |
| :--- | :--- |
| L'ordre nou dels enters (signe i magnitud i Ca1 abans de Ca2) i el desbordament en un apartat propi | Reordenació (D-128) |
| La retallada de la multiplicació i la divisió en Ca2, i del model de von Neumann sense figura | Retallada (D-128) |
| «Excés (o en desplaçament)» i «el rang simètric amb el de Ca2» en lloc del rang explícit | El rang explícit de `27011d2` diu més; el sinònim no és al lèxic (`24_specs/termes.toml`) |

## Com es fa servir

Des d'aquest directori:

```bash
quarto preview D1.qmd    # obre el navegador i refresca en desar
quarto render            # tots els .qmd (no els de llibre/): un .html autocontingut al costat de cada un
```

**Versió PDF**: `./pdf.sh` (o `./pdf.sh D1.html`), després del render, fa un `.pdf` al costat de cada `.html` amb Chrome o Chromium sense interfície i el mode d'impressió de revealjs (`?print-pdf`): una pàgina per diapositiva, les aparicions progressives ja fetes, el tema clar i sense notes. Cal connexió (MathJax). Els `.pdf` no es versionen. El botó de baixada (a dalt a la dreta, com a la web del llibre) enllaça el `.pdf` del mateix nom, al mateix directori.

Cada `.html` porta a dins les figures i l'estil, i es pot passar com un sol fitxer. Les fórmules (MathJax) es carreguen de la xarxa en obrir-lo. Els `.html` no es versionen; l'única excepció és `tema.html`, que no és una sortida sinó el botó del tema.

**Tema clar i fosc.** Sense cap tria, les diapositives fan servir el tema que demana el navegador (`prefers-color-scheme`). L'interruptor (a dalt a la dreta, el mateix de la web del llibre) o la tecla **T** el canvien, i el navegador ho recorda. Els colors són a `estil.scss` («Tema clar i fosc»): la paleta fosca és la de les figures del llibre (`24_specs/svg.md §13`), i el codi fa servir `a11y-dark`, com el llibre en fosc. Les figures, en fosc, s'inverteixen conservant el to (un filtre CSS), en lloc de fer-ne una variant per `gen_dark.py`, perquè aquest projecte no té pre-render.

Aquest directori és un projecte Quarto a part del llibre (`_quarto.yml`), i el render del llibre no el llegeix. Quarto no veu cap fitxer d'entrada si la ruta passa per un directori ocult: des d'un *worktree* de `.claude/worktrees/`, `quarto render D1.qmd`, amb el nom del fitxer, sí que funciona (comprovat el 2026-12-08).

**El llibre** ([D-131](../24_specs/registre_de_decisions.md#d-131)). La part «Diapositives» del llibre té una pàgina per tema, `llibre/Dx.qmd`, amb la presentació incrustada i els enllaços a `Dx.html` i `Dx.pdf`, que el llibre copia com a recursos (`resources:` del `_quarto.yml` del llibre). El render d'aquest directori exclou `llibre/`, i el del llibre en treu la part del PDF. L'ordre: el llibre (`make`, per a les figures generades), les diapositives (`quarto render` i `./pdf.sh`) i el llibre una altra vegada, perquè en copiï l'HTML i el PDF. Les pàgines de `llibre/` no es poden renderitzar soles (`quarto render 05_diapositives/llibre/D1.qmd`): Quarto les renderitza amb el projecte més proper, que és aquest, sense les variables ni les referències del llibre (comprovat el 2026-12-08); cal el render del llibre sencer. Un tema nou: el seu `Dx.qmd`, la seva pàgina a `llibre/` i la seva línia a la part «Diapositives» del `_quarto.yml` del llibre.

**Etiquetes** ([D-131](../24_specs/registre_de_decisions.md#d-131)). Cada versió que es presenta o es distribueix porta una etiqueta anotada `diapositives/<AAAA-MM-DD>-classe<N>-<M>`: la data del tall i les classes que conté, en la numeració seguida del pla de sessions (la classe N és la «Sessió N» de les diapositives). El missatge diu per a què és i la base dels materials.

| Etiqueta | Contingut | Per a |
| :--- | :--- | :--- |
| `diapositives/prototip-2026-12-09` | El prototip i la sessió 2 de D1 | La reunió del grup del 9-12-2026 (primera versió) |
| `diapositives/prototip-2026-12-09-v2` | El prototip i la sessió 2 de D1, amb el tema clar i fosc i les notes de l'orador | La reunió del grup del 9-12-2026 |
| `diapositives/2026-12-08-classe1-6` | D1 (classes 1 i 2) i D2 (classes 3–6), i la part «Diapositives» del llibre | La reunió del grup del 9-12-2026 |

## Convencions

- **Un `.qmd` per tema, amb el prefix D** (`D1.qmd`, `D2.qmd`…, decisió de l'usuari, 2026-12-06), amb un `#` per sessió («Sessió 2»). Cada `##` és una diapositiva, en Markdown pla. `prototip.qmd` té un exemple de cada tipus, amb un comentari que explica com s'escriu.
- **Res abans del primer `#` o `##`**, ni un comentari HTML: revealjs en faria una diapositiva en blanc. Els comentaris generals del fitxer van a la capçalera YAML, amb `#`.
- **Blocs `:::`**: només els callouts, les columnes (`.columns` amb `.column` a dins), les notes de l'orador i les classes de sota. Cap bloc més imbricat.
- **Notes de l'orador**: `::: {.notes}` al final de la diapositiva, en una llista d'una a quatre línies, i només on aporten alguna cosa: el que cal dir i no és escrit (el perquè, l'enllaç amb el que ve), l'error típic o la pregunta per a la classe i, als problemes, on s'encallen. A la diapositiva de títol de cada sessió, el pla de temps (pla de sessions) i les prescindibles. No és un guió per llegir. La tecla **S** obre la vista de l'orador. Qualsevol que tingui l'`.html` les pot veure: no hi va res que l'estudiantat no pugui llegir.
- **Dades del grup**: només URL genèriques: [horaris](https://www.fib.upc.edu/ca/graus/grau-en-enginyeria-informatica/horaris), [professorat](https://docencia.ac.upc.edu/FIB/grau/EC/) i [exàmens](https://www.fib.upc.edu/ca/graus/grau-en-enginyeria-informatica/examens). Cap nom, horari, aula ni data (regla de l'usuari, 2026-12-06).
- **Callouts**: els tipus i els colors del llibre, sense etiqueta i amb el títol escrit: `callout-note` «RISC-V», `callout-important` «Criteri EC», `callout-caution` «Essencial», `callout-tip` «Exemple». L'aprofundiment (`callout-warning`) no es fa a classe.
- **Codi**: ` ```c ` i ` ```s ` (amb el ressaltat de RISC-V i RARS del llibre, `24_specs/riscv.xml`); les operacions bit a bit, en un bloc sense llengua.
- **Aparicions progressives**: `. . .` en una línia sola. No compten com a diapositiva.
- **Problemes**: l'enunciat i la solució, a les diapositives marcades amb `{.problema}`, amb l'identificador a dalt (`[`exr-…`]{.petit}`). El text és el de `02_problemes/` i `03_solucions/`; si s'hi canvia res, primer es canvia al llibre.
- **Classes d'estil** (`estil.scss`, l'única font d'estil):

  | Classe | On | Què fa |
  | :--- | :--- | :--- |
  | `{.problema}` | títol de la diapositiva | títol verd amb una banda a l'esquerra: diapositiva d'un problema |
  | `{.prescindible}` | títol de la diapositiva | es pot saltar si no hi ha temps (2 o 3 per sessió); un rombe gris al títol, només a la vista de l'orador (tecla S), no al projector |
  | `.petit` | span o bloc | text més petit, per a una nota |
  | `.clau` | bloc | la idea que cal endur-se'n, en una línia |

## Estat

| Fitxer | Sessions fetes | Pendent |
| :--- | :--- | :--- |
| `prototip.qmd` | — | Revisió de l'usuari: el format de cada tipus de diapositiva |
| `D2.qmd` | Sessions 3–6 | Revisió de l'usuari (les millores de l'A2 de `main` confirmades, I1–I18, ja hi són: «A2») |
| `D1.qmd` | Sessions 1 i 2 | Revisió de l'usuari, amb l'anàlisi a fons dels canvis de T1–T3 (sessió futura) |
