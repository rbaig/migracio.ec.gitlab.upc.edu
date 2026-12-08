# TODO

Tasques pendents i decisions obertes. Ha de quedar buit: cap entrada viva.

**Format de cada entrada** ([D-122](24_specs/registre_de_decisions.md#d-122)). Què cal fer i per què, la comprovació que la sosté (l'ordre, amb la data o el commit de la mesura) i, una sola vegada, d'on surt: qui ho va demanar o observar, i quan. Una declaració vigent de l'usuari s'hi registra en prosa ([D-63](24_specs/registre_de_decisions.md#d-63)); una cita literal, només si en fixa l'abast. **Una entrada que canvia s'edita al lloc**: el que ja no és cert en surt, sense «fins al … deia …», sense la xifra d'abans al costat de la nova i sense encadenar qui va dir què. **Una entrada que es tanca s'esborra**, i el commit que la treu en diu el motiu; abans, les declaracions vigents de l'usuari que hi consten passen on siguin vigents. El text d'abans és a git.

---

## Decisions obertes

Decisions pendents de criteri. Un cop preses, han d'aterrar a `13_contrib.qmd`. 🗓️ marca les opcions per a la reunió de coordinació del 2 de novembre del 2026 (l'usuari, 2026-10-12, literal: «Només anota aquestes opcions a `TODO.md`. Vull consensuar les decisions a la reunió.»).

- **Branques del remot: esborrar les branques de revisió és decisió del grup** (2026-09-23). Les branques de revisió d'`origin`:

  | Branca | MR | A `main` | Estat |
  | :--- | :--- | :--- | :--- |
  | `temes456` | `!7`, T4–T6 | `451c3ef`, commit de fusió (2026-10-01) | **Activa de nou**: 4 commits que no són a `main` (`202b06b`–`6494cc2`, 3 i 4-12-2026), a P6, S4, S5 i S6; la fusió de prova és neta |
  | `contingut/t3-traduccio` | `!5`, T3 | `ab48732`, port hunk a hunk (2026-10-01) | No n'és ancestre, perquè el port és un commit nou: `git merge-base --is-ancestor` hi dirà «fora» |
  | `contingut/diapositives` | — | No s'hi fusiona encara | Les diapositives (D-128–D-131), no és de revisió: **es manté**. Etiqueta de la reunió del 9-12: `diapositives/2026-12-08-classe1-6` |
  | `tema8` | `!8`, T8 | `80f8946`, commit de fusió de l'usuari (2026-10-06) | **Revisió parcial**, fins a §8.7 exclosa. Ja no és a `origin` (2026-12-05) |
  | `tema9` | — | No s'hi ha fusionat | **Nova** (2026-12-07): 9 commits d'A9 (`0dc1ac2`–`a961648`), que també toquen P9, S9, `11_riscv.qmd`, `13_contrib.qmd`, el registre de decisions, `21_riscv/`, `registres.toml`, `svg.md`, `comprova.py`, `figlib.py`, `gen_T9.py`, `gen_regs.py` i el `Makefile`; la fusió de prova és neta |

  Les reescriptures d'A1–A2 (`!10`, `b10e4f5`, 2026-11-04) i d'A3 (`!11`, `7d3984e`, 2026-11-30) es van fusionar i les seves branques ja no són a `origin`. `build` només és al mirall de GitHub (sortida de CI) i no s'ha de tocar. Les branques es mesuren amb `git ls-remote`, dient de quin remot (regla 13 de la skill `escombrada`). 🗓️ Opcions: (a) conservar-les totes; (b) arxivar `temes456` i `contingut/t3-traduccio` amb l'etiqueta d'arxiu de `13_contrib.qmd §Convenció de noms de branques` i esborrar-les, i mantenir `tema8` fins que el revisor de T8 acabi (recomanació de Claude Code); (c) arxivar-les i esborrar-les totes tres. Executar-ho, quan es decideixi, és feina de Claude Code.

  ```bash
  git fetch --prune origin && git ls-remote --heads origin               # contingut/diapositives, contingut/t3-traduccio, main, operacions, tema9, temes456, worktree-fix-ci-auto-riscv (2026-12-07)
  git rev-list --count origin/main..origin/temes456                      # 4 (2026-12-07)
  git rev-list --count origin/main..origin/tema9                         # 9 (2026-12-07)
  git merge-tree --write-tree --name-only origin/main origin/<branca>    # fusió de prova abans de tocar un fitxer que la branca també toca (D-64)
  ```

- **A6: la pregunta de la productivitat, que la revisió externa de T4–T6 va treure** (2026-10-06). La fusió de `temes456` (`451c3ef`) va treure de `#tip-rendiment-avio` i `#tip-rendiment-cpu` la pregunta «Quin té més productivitat?»: la pregunta és només «Quin té més rendiment?», i la resposta encara parla de la productivitat de B. 🗓️ Opcions: (a) tornar a posar la pregunta, per exemple «Quin té més rendiment? I més productivitat?», perquè els exemples són per contrastar les dues coses i els títols diuen «Rendiment i productivitat…» (recomanació de Claude Code); (b) treure de les respostes la frase de la productivitat.

  ```bash
  git grep -n "productivitat major" -- 01_apunts/A6.qmd   # :39 i :48 (2026-10-09)
  ```

- **Exemples plegables a l'HTML, i el títol de les solucions** (petició de l'usuari, 2026-10-08; [D-90](24_specs/registre_de_decisions.md#d-90)). El pilot de T1 és fet: `25_scripts/plegables.lua` plega a l'HTML el div `.resposta` dels exemples (**Pregunta** → **Solució** → **Resposta**); la reescriptura d'A1 (`!10`) en va treure els cinc divs, i A1 ja no en té cap (punt 4 de l'entrada «Reescriptura d'A1–A3»). Les solucions dels problemes ja surten sota l'enunciat a l'HTML (punt 1 de l'entrada següent). ⚠️ Al PDF, cada enunciat de P1–P9 remet a la seva solució amb «Solució 19.1», i el títol de la solució, que és un `.callout-tip`, diu «Exemple 19.1: Solució: …» (a les pàgines S de l'HTML, igual): l'enllaç porta a un bloc que es diu «Exemple». Proposta de Claude Code: que el títol digui «Solució 19.1: …» (un filtre o una clau de `language:`, per investigar) i treure el «Solució:» que repeteix cada `## Solució: …`. Des de `531447e` (les remissions de P2–P9 al PDF), la comprovació de taules avisa que la taula de `12_sigles_simbols.qmd:172` queda partida entre dues pàgines; no s'ha comprovat si l'avís ja hi era abans, i és probable que el canvi de paginació l'hagi fet sortir. 🗓️ Queda: marcar a mà el div `.resposta` dels exemples amb **Pregunta** d'A3 (1), A6 (5) i A7 (4), que són d'A1–A8 (recomanació de Claude Code: després de la revisió externa, D-65).

  ```bash
  git grep -c '@sol-' -- 02_problemes | wc -l                                         # 0 fitxers (les remissions i les solucions encastades les genera el filtre)
  git grep -c '{\.resposta}' -- 01_apunts | wc -l                                    # 0 (b335b0d): A1 en tenia 5 a 27011d2
  git grep -c '\*\*Pregunta\*\*' -- 01_apunts                                          # A3 1, A6 5, A7 4 (b335b0d)
  git grep -h -c -E '^:{3,} *\{#sol-' -- 03_solucions | awk '{s+=$1} END{print s}'   # 113 (b335b0d)
  ```

- **Problemes i solucions: decisions per a la reunió de coordinació del 2 de novembre del 2026** (decisió de l'usuari, 2026-10-09: «Apunta-ho com a decisió que cal prendre a la reunió del 2 de novembre, la propera reunió de coordinació»; són decisions per consensuar amb els col·legues, i l'usuari porta una posició a cada una).

  1. **Solucions encastades sota l'enunciat, a l'HTML** (a partir del pilot de T1, D-90). L'usuari: «La separació entre Apunts i Problemes-Solucions em sembla justificada perquè es pot donar el cas de voler tenir tots dos recursos oberts al mateix temps, però "Problemes" i "Solucions" oberts a l'hora no em sembla un cas d'ús realista. Em sembla que és una decisió que hauré de consensuar amb els meus col·legues.» De les dues opcions de Claude Code, tria l'**(A)**, «Les fonts no canvien»: els fitxers P i S continuen separats, i un filtre encasta cada solució, plegada, sota el seu enunciat a l'HTML; el PDF conserva la part «Solucions» separada, perquè en paper no es pot plegar i imprimir només els enunciats és un ús real. La (B), ajuntar les fonts (un fitxer per tema, i un filtre que mogui les solucions al final del PDF), queda descartada. **L'encastat és fet** (l'usuari, 2026-12-08: «Integrar Sx a Px», per a la reunió del grup del 9-12-2026; D-90): a l'HTML, cada enunciat de P1–P9 que té solució la porta al final, plegada; al PDF, la remissió. 🗓️ Per a la reunió: (a) la part «Solucions» de l'HTML, que l'usuari vol conservar de moment (2026-12-08); treure-la demana dos renders, un per format (perfils de Quarto, una llista de capítols per format), i tocar el CI de publicació; (b) si l'encastat es dona per bo.
  2. **Solucions a tots els problemes** ✅ Acordat a la reunió; l'usuari ho dona per ferm (2026-12-05), i és la regla de D-73. En falten 76 de 189; els 54 problemes del pla de sessions i els 9 de reserva ja en tenen, i per això les diapositives no n'esperen cap (mesurat el 2026-12-06). Queden per decidir dues coses: si algun problema es reserva per fer-lo a classe o per a l'avaluació (llavors, la solució es publica més tard, amb l'interruptor del punt 4), i qui revisa les solucions noves. Feina de solucions: Opus amb effort alt (`CLAUDE.md §Model i effort`), amb RARS per al codi, per tema.
  3. **Solucions del laboratori**. L'usuari: «Jo soc partidari de fer-ho.» **Fet**: els 43 exercicis del laboratori ja porten la solució al font, just sota l'enunciat (`13_contrib.qmd §Laboratori`, «enunciat en `{#exr-...}` + solució en `{#sol-...}`»), i la versió publicada les mostra sense plegar («Solució 29.1» a L2, comprovat el 2026-10-09 a `rbaig.github.io`). La decisió és, doncs, si la versió dels estudiants les manté i **quan**. Les sessions s'avaluen: el treball previ es lliura abans de la sessió, i la nota es posa durant la pràctica, amb la verificació de les respostes i les preguntes del professor (`index.qmd §Qualificació`); l'avaluació continuada és el 15 % de NL, i NL, el 20 % de NF: el 3 % de la nota final. Amb la solució visible abans de la sessió, el treball previ es pot copiar. **Valoració de Claude Code**: a favor, publicant les de cada sessió quan s'ha avaluat. És un interruptor del render (un filtre que amagui els `#sol-` del laboratori fins a la sessió que es vulgui), i el mateix serviria per als problemes del punt 2. Si es publiquen des del principi, la nota de la sessió descansa en la verificació a la pràctica.
  4. **Quan es publiquen les solucions: un interruptor del render** (recomanació de Claude Code; l'usuari, 2026-10-09: «Apunta-ho a `TODO.md`»). Publicar les solucions de cada sessió del laboratori un cop avaluada, i, si la reunió en reserva algun (punt 2), les dels problemes reservats quan toqui. Proposta d'implementació, per acabar de decidir en fer-ho: un paràmetre del render amb el que ja es pot publicar (l'última sessió avaluada, i els problemes reservats ja alliberats), llegit pel `Makefile` i pel CI de publicació, i un filtre Lua que tregui de l'HTML i del PDF els blocs `#sol-` que encara no toquen. Les remissions que hi apunten han de sortir alhora, o Quarto avisa d'una referència no resolta: les que el pilot afegeix als enunciats (D-90) i les 5 `@sol-` del laboratori (L3 1, L4 1, L6 3). Ha de funcionar abans que la versió dels estudiants es publiqui: avui la versió publicada a `rbaig.github.io` ja mostra totes les solucions. Si la reunió ho aprova, és una sessió curta (Opus, effort mitjà). ✅ **Recomanació de Claude Code acceptada per l'usuari** (2026-10-12, «Les teves recomanacions»): fer-lo ara, en una sessió nova, perquè la versió publicada ja mostra totes les solucions del laboratori, amb una configuració per defecte que publica el mateix que avui; la reunió decideix què s'amaga i quan.

  ```bash
  git grep -o -I -E -e '^:{3,} *\{#exr-' -- 02_problemes | wc -l    # 189 (2026-12-06, 530d904): P1 15, P2 31, P3 37, P4 32, P5 22, P6 14, P7 16, P8 10, P9 12
  git grep -o -I -E -e '^:{3,} *\{#sol-' -- 03_solucions | wc -l    # 113 (2026-12-06, 530d904): S1 15, S2 16, S3 14, S4 17, S5 14, S6 14, S7 8, S8 7, S9 8; 76 problemes sense solució
  git grep -o -I -E -e '^:{3,} *\{#sol-' -- 04_laboratori | wc -l   # 43: L1 7, L2 8, L3 6, L4 4, L5 4, L6 14 (i 43 #exr-)
  git grep -o -I -E -e '@sol-' -- 04_laboratori | wc -l               # 5 (2026-10-09): L3 1, L4 1, L6 3, totes a solucions del laboratori
  ```

- **Nota per als revisors externs, `24_specs/revisio_externa.md`** (decisió de l'usuari, 2026-10-14, en la neteja dels fitxers operatius: el fitxer no s'esborra). És l'esborrany de la fase 8 (2026-10-12), amb les convencions noves des del 2026-10-06 i l'estat de cada fitxer d'A1–A8. 🗓️ A la reunió cal decidir si es distribueix, i com es manté: les xifres de la taula d'estat són d'una mesura (`281606d`), i la llista de convencions creix amb cada D-n nova.

  ```bash
  git log --oneline -1 -- 24_specs/revisio_externa.md   # l'última versió
  ```

- **Revisió de T1–T3: decisió sobre la reescriptura d'A1–A3 (`!10`, `!11`)** (decisió de l'usuari, 2026-12-07). La discussió amb l'equip de T1–T3 parteix de l'informe del 2026-12-07, `informe_revisio_A1-A3_2026-12-07.md`, que és fora del repositori: l'usuari el puja al Drive de l'assignatura. Els punts concrets que ja hi ha registrats són a l'entrada «Reescriptura d'A1–A3» de §Tasques transversals.

- **D-127 i D-25: l'etiqueta `main:` al punt d'entrada dels programes de la teoria** (l'usuari, 2026-12-07: punt de l'ordre del dia de la reunió del grup del 9-12-2026). La D-127, que va afegir `8e067f7` en reescriure A3, admet `main:` a la teoria i restringeix la D-25 (el punt d'entrada no porta etiqueta) al laboratori.

  ```bash
  git show 8e067f7 -- 24_specs/registre_de_decisions.md 13_contrib.qmd   # la D-127 i el canvi de la D-25
  ```

- **PDF: separar el llibre en apunts i problemes-solucions, i un PDF de diapositives** (preguntes de l'usuari, 2026-12-08: si ha arribat el moment de fer un PDF dels apunts, un altre dels problemes i les solucions, i un tercer de les diapositives, i si les diapositives van en un fitxer per tema o en un de sol). Avui: el llibre fa un sol PDF, i les diapositives, un PDF per tema (`05_diapositives/pdf.sh`: Chrome sense interfície i el mode d'impressió de revealjs, una pàgina apaïsada per diapositiva, en clar i sense notes), fora del PDF del llibre (D-131). Valoració de Claude Code: (1) les diapositives, fora del PDF del llibre (són apaïsades i repeteixen els apunts) i un fitxer per tema, que es pot publicar a mesura que es fan les classes; un recull de tot el curs, si cal, és un `pdfunite` dels de cada tema; (2) separar el llibre té un cost: les remissions dels problemes als apunts («Vegeu Secció 1.3») passen a ser d'un altre fitxer. La manera més barata és partir el PDF únic per les parts (`qpdf --pages`), conservant-lo sencer: els números no canvien, però els enllaços d'un fitxer a l'altre deixen de funcionar. Fer-ne dos llibres de Quarto (perfils) deixaria aquestes remissions sense resoldre. 🗓️ Per decidir: l'usuari, i, si cal, la reunió del grup.

---

## Tasques transversals

- **Diapositives de la primavera del 2026-2027** (`13_contrib.qmd §Diapositives`, [D-128](24_specs/registre_de_decisions.md#d-128), [D-129](24_specs/registre_de_decisions.md#d-129), [D-130](24_specs/registre_de_decisions.md#d-130), [D-131](24_specs/registre_de_decisions.md#d-131)). Branca `contingut/diapositives`, a `05_diapositives/`: el prototip, `D1.qmd` (sessions 1 i 2) i `D2.qmd` (sessions 3–6) són fets, amb el tema clar i fosc, les notes de l'orador, els botons de la web (tema i PDF) i la versió PDF (`pdf.sh`); el llibre té una part «Diapositives», només a l'HTML, amb una pàgina per tema (D-131). La versió de la reunió del grup del 9-12-2026 és l'etiqueta `diapositives/2026-12-08-classe1-6`, amb D1 i D2 sencers; les etiquetes i el seu contingut són a `05_diapositives/README.md`, «Etiquetes». L'usuari dona per bones les notes de la sessió 2 (2026-12-06): la política de `05_diapositives/README.md`, «Convencions», s'aplica a totes les sessions. L'ordre de la feina el decideix Claude Code, que diu a l'usuari què ha de revisar a cada moment (l'usuari, 2026-12-06). Pendent:
  1. **El Firefox**: de vegades una diapositiva surt sense el text de les fonts incrustades (títols, text i fórmules), i es corregeix recarregant (observació de l'usuari, 2026-12-06). `714bad4` hi força un redibuixat quan les fonts i MathJax són llestos. No s'ha pogut reproduir: si torna a passar, cal una altra solució.
  2. **Revisió de D1, i els comentaris de l'usuari a D1 i a A2** (decisió de l'usuari, 2026-12-06), en sessions a part (Opus, effort alt). L'usuari en té comentaris, i en vol sessions dedicades; la planificació és de Claude Code (l'usuari, 2026-12-08): (a) després de la reunió del 9-12, els comentaris de D1, amb el que hi decideixi la reunió (D-127 i D-25, I19, la solució c del 2.26); (b) a continuació, els comentaris d'A2, classificats: els que van a D2 i els que toquen `01_apunts/A2.qmd`, que s'han de coordinar amb l'equip de T1–T3 (D-65); (c) després, la sessió 7 (punt 3). L'anàlisi a fons dels canvis dels revisors de T1–T3 ja és feta: és l'informe del 2026-12-07 (entrada «Revisió de T1–T3» de §Decisions obertes). L'usuari: `A1_abstraccio_capes.svg` «no hauria de ser-hi; durant la redacció d'A1.qmd havíem arribat a la conclusió que aquesta figura és conceptualment errònia» (`f601043` la va treure de D1). Es fa després de la reunió del grup del 9-12-2026 (l'usuari, 2026-12-07). L'inventari de les millores de l'A2 de `main` és fet: l'usuari en va confirmar les recomanacions el 2026-12-08, i `247b095` les incorpora a D2 (I1–I18; README, «A2»).
  3. **La resta de sessions**, segons el pla de sessions del 5-12-2026 (fora del repositori), un `Dx.qmd` per tema; la següent, la sessió 7, que obre `D3.qmd` (T3). Tots els problemes del pla tenen solució (punt 2 de l'entrada de la reunió del 2-11).
  4. **El test de l'examen**: el T9 només s'avalua al test, i al test hi ha preguntes de tots els temes (l'usuari, 2026-12-06). Cal revisar si les preguntes són de vertader o fals o amb més opcions, perquè amb vertader o fals surten notes molt baixes. Per a la reunió de coordinació.
  5. **I19, el salt de línia** (l'usuari, 2026-12-08: es registra perquè no es perdi). L'A2 de `main` (`530d904`, la reescriptura de T1–T3) diu: «A EC, el caràcter `'\n'` es tradueix per un únic salt de línia (codi `0x0A`)». És un criteri nou, que l'A2 de `27011d2` no tenia; no entra a les diapositives fins que es decideixi amb la revisió de T1–T3 (entrada «Revisió de T1–T3» de §Decisions obertes; README de les diapositives, «A2»).
  6. **La solució c) d'`exr-t2-vectors-bucle` (S2) fa servir `t1` de temporal**, i l'enunciat hi té `suma` (observació de Claude Code, 2026-12-08): en acabar, `t1` val una adreça (`0x10010028`, comprovat a RARS 1.6). Les diapositives (sessió 6) reprodueixen la solució tal com és. Per decidir: deixar-ho, perquè c) no fa servir `suma`, o canviar-hi el temporal a la S2 (els set registres `t` ja hi són ocupats: caldria un altre registre, per exemple `a0`) i després a les diapositives.
  7. **`verifica_taules.py` mesura les taules de `05_diapositives/`** com si anessin al PDF del llibre (observació de Claude Code, 2026-12-08): llegeix tots els `.qmd` versionats (`git ls-files`), i a `contingut/diapositives` en dona avisos de `D2.qmd` (2 de 44), que el PDF no porta. Cal excloure-hi `05_diapositives/`, a la mateixa branca.

- **Reescriptura d'A1–A3 (`!10`, `!11`): punts per tractar amb l'equip de T1–T3** (inventari del 2026-12-05; decisió de l'usuari del mateix dia: es registren i no es toquen, D-65). Els dos errors evidents ja són esmenats (la frase tallada d'A3 §Traducció dels operadors C `<<` i `>>`, i «desreferències», que faltava al diccionari), i també les remissions de `13_contrib.qmd` als callouts que van desaparèixer. Queden:
  1. **Remissions per posició a blocs de codi** (regla L7, `13_contrib.qmd §Callouts`): 8 a A2 («aquest bloc», «codi següent», «declaració següent»…). Cal `@lst-`.
  2. **`A1_abstraccio_capes.svg`, figura nova**: 3 traços tapats per un `rect` posterior (`24_specs/svg.md §7`, D-99). La MR `!10` diu que és intencionat; la comprovació hi dona avís igualment.
  3. **La convenció de les expressions aritmètiques als operands** (s'admeten a la teoria, als problemes i als exàmens) ja no té cap callout als apunts; S4 continua dient-la sense remissió. `#imp-convencions-ec`, el resum de les convencions d'EC on remetia D-85, tampoc no hi és. La MR `!10` ho deixa com a punt obert.
  4. **El pilot dels exemples plegables (D-90) ha perdut A1**: A1 ja no té cap div `{.resposta}`, i `plegables.lua` no hi plega res.
  5. **Remissions perdudes a altres fitxers**: `6aa1c8c` va treure d'A4, A5, A8, S2, S4, L1, `11_riscv.qmd` i `RARS_directives.qmd` les remissions a etiquetes que van desaparèixer (les dels formats d'instrucció, `@sec-entorn-autonom-bare-metal`, `@cau-void-main`, `@sec-extensio-m-t2`, entre d'altres).
  6. **«(0s i 1s)»** a A1 §Etapes de traducció: LanguageTool hi dona un avís (`ZERO_O`, `make comprova-tot`); la forma és col·loquial.
  7. **Lèxic**: `6aa1c8c` i `8e067f7` van treure de `24_specs/termes.toml` i de `diccionari_termes.txt` els termes i les sigles que el text nou ja no feia servir. Si el contingut retallat torna als apunts, cal tornar-los a posar.

  ```bash
  python3 25_scripts/comprova.py --base 27011d2 --sense-render   # punts 1 i 2 (el 6, amb make comprova-tot): 8 avisos L7 a A2 i 1 de vores (2026-12-05, ab6af52)
  git grep -c '{\.resposta}' 27011d2 -- 01_apunts/A1.qmd; git grep -c '{\.resposta}' -- 01_apunts/A1.qmd   # punt 4: 5 i cap
  git show --stat 6aa1c8c                                        # punt 5
  git diff 27011d2 HEAD -- 24_specs/termes.toml                  # punt 7
  ```

- **Canvis als materials per a les diapositives de la primavera del 2026-2027 (M1–M7)** (decisions de l'usuari, 2026-12-05; la llista és a `concurs-agregat/tmp/ec-slides-canvis-20261205-1255.md` §4, fora d'aquest repositori). La base de les diapositives és [D-128](24_specs/registre_de_decisions.md#d-128). M1 i M4–M7 són fets (`git log --grep '^M[1-7]:'`); l'equip de T1–T3 n'ha de rebre un avís pels que toquen el T3 (M1 i M5, D-65), i l'envia l'usuari. Queden:
  - **M2** (remissió inversa des de P6) i **M3** (reordenar P4, S4, P5, S5, P7 i S7): esperen que es fusioni `temes456`, que toca P6, S4 i S5.

  ```bash
  git diff --name-only origin/main...origin/temes456   # P6, S4, S5, S6 (6494cc2, 2026-12-05)
  ```

- **Registres que es mantenen a mà: quins es poden generar d'una sola font** (petició de l'usuari, 2026-10-13). El patró de [D-115](24_specs/registre_de_decisions.md#d-115) (un fitxer de dades, una taula generada en renderitzar amb `25_scripts/taula_md.py`, i una comprovació contra el que descriu) es pot aplicar als registres del punt 3 de `13_contrib.qmd §Registres`, que es mantenen a mà i que `comprova.py` només vigila: l'arbre del `README.md` i les taules de la guia de les peces del render, del directori `.claude/` i dels sufixos d'origen. També hi ha llistes que repeteixen dades d'un altre fitxer, com `GENERADORS` de `25_scripts/inventari_figures.py`, que repeteix el `pre-render` de `_quarto.yml` i la taula dels sufixos d'origen; no s'han inventariat. Les taules de `21_riscv/` ja es van valorar el 2026-10-12 (recomanació de Claude Code, acceptada per l'usuari): no passen a `.json` ni a `.toml`, perquè una font estructurada demana un generador nou i una dependència més del render, i no hi ha cap problema concret que ho justifiqui; es pot tornar a plantejar si mai cal validar-ne el contingut (que cada instrucció tingui el format i l'operació coherents). Les taules Símbols i Notació de `12_sigles_simbols.qmd` no hi entren: tenen una sola font, i passar-les a un fitxer de dades només en canviaria el format. Primer, l'inventari, amb la proposta per a cadascun (generar-lo, comprovar-lo o deixar-lo com és); sense tocar A1–A8.

  ```bash
  sed -n '/^#### Registres/,/^### Verificació de l/p' 13_contrib.qmd    # els tres punts
  grep -n 'gen_' _quarto.yml 25_scripts/inventari_figures.py              # el pre-render i GENERADORS
  ```

- **Remissions per posició a exemples i taules** (observació de Claude Code, 2026-10-13). `13_contrib.qmd §Callouts` demana referenciar els callouts amb `@prefix-etiqueta`, i el corpus hi remet per posició 7 vegades: «l'exemple anterior» (A2, a `#tip-load-half-byte-unsigned`; A3, a §Resultat de l'enllaçament dels mòduls A i B; A8, abans de `@fig-mv-traduccio`), «els exemples següents» (A7, A9 dues vegades) i «les taules següents» (A2, les mides dels tipus de C). Escombrada amb veredicte cas a cas, que ho decideixi: un exemple sense etiqueta, o una sèrie d'exemples presentada per un paràgraf, potser no en necessita. A2, A3, A7 i A8 són a l'abast de la revisió externa: abans d'avisar-ne els equips, o coordinat amb ells (D-65).

  ```bash
  git grep -o -I -E -i -e '\b(exemples?|figures?|taules?|callouts?) (següents?|anteriors?)\b' -- '*.qmd' ':!TODO.md' ':!24_specs/registre_de_decisions.md' ':!24_specs/revisio_externa.md' ':!24_specs/lexic/' ':!.claude/' ':!13_contrib.qmd' | wc -l   # 7 (0e5431d): A2 2, A3 1, A7 1, A8 1, A9 2
  ```

- **Autoproves de les comprovacions que fan servir eines externes** (petició de l'usuari, 2026-10-14, literal: «M'interessa que hi hagi un sistema bastant complet de testos automàtics, per exemple, pels revisors externs.»; [D-120](24_specs/registre_de_decisions.md#d-120)). `25_scripts/autoproves.py` prova les comprovacions de Python pur (`13_contrib.qmd §Autoproves de les comprovacions`). Queden les que depenen d'una eina externa o de les figures: l'ortografia (`ortografia.py`, hunspell), la gramàtica (`gramatica.py`, LanguageTool i Java), les taules del PDF (`verifica_taules.py`, fontTools i les fonts del PDF), els programes del laboratori (`verifica_laboratoris.py`, RARS i Java), les figures (`inventari_figures.py`, `comprova_vores.py`), els fitxers orfes (`orfes.py`) i `escombrada.sh`. Proposta de Claude Code: una bateria per eina, que surti com a «omesa» si l'eina externa no hi és, com fan les comprovacions mateixes; la CI del mirall, que les té, les passaria sempre.

  ```bash
  python3 25_scripts/autoproves.py --llista | grep -c '^[a-z]'   # 10 bateries (fe52afc)
  ```

---

## Tasques per tema

### T8

- **Per al revisor de T8** (decisió de l'usuari a la fase 8a: ho decideix el revisor; també és a `24_specs/revisio_externa.md`). A8 `#sec-mv-vipt` diu «És una condició suficient per evitar l'aliàsing en una memòria cau VIPT, no una equivalència amb la PIPT en tots els aspectes» (`9db74b7`). Amb $N_C \cdot B \le T$, una VIPT tria el mateix conjunt i compara la mateixa etiqueta física que una PIPT de la mateixa geometria: fan els mateixos encerts i les mateixes fallades. Si es volia dir «suficient, però no necessària», ho ha de decidir el revisor.

---

## Tasques globals

### Contingut global

- **PDF: la numeració de les taules i de les figures als capítols sense número** (petició de l'usuari, 2026-10-10). Mesurat al PDF de `ccedc54`: la Presentació diu «Taula 1», «Taula 2»… (4 taules), sense prefix; i el glossari (`12_sigles_simbols.qmd`), «Taula 6.4» a «6.8», com si fossin taules d'un capítol 6 (probablement el comptador del capítol numerat anterior, el laboratori 6, per comprovar). A l'HTML, «Taula 1», «Taula 2»…, sense prefix. Cal decidir com han de sortir: sense número, amb un prefix propi o numerades a part (recomanació de Claude Code: sense número a la Presentació, i amb un prefix propi al glossari, «Taula G.1»). No toca A1–A8: és de `_quarto.yml` o de `preamble.tex`.

  ```bash
  pdftotext -layout _book/Estructura-de-computadors.pdf - | grep -o -E "(Taula|Figura) [0-9]+(\.[0-9]+)?\.?:" | sed -E 's/[0-9]+/N/g' | sort | uniq -c
  ```

- **Número de capítol dels problemes, les solucions i el laboratori: un a l'HTML i un altre al PDF** (observació de Claude Code, 2026-10-13). `preamble.tex` fa `\counterwithin{chapter}{part}`, i el PDF reinicia el número de capítol a cada part; l'HTML els numera seguits, del 1 (A1) al 33 (L6). Totes les remissions numerades de P, S i L surten diferents als dos formats: el primer problema de P2 és «Problema 11.1» a l'HTML i «Problema 2.1» al PDF, i el primer exercici de L2, «Exercici 29.1» i «Exercici 2.1» (mesurat a `0e5431d`). A A1–A9 coincideixen. Cal decidir quina numeració es vol abans de l'inici de les classes (`CLAUDE.md §Flux de treball`), o deixar-ho com a no coincidència acceptada i documentar-ho. No toca A1–A8: és de `preamble.tex` o de l'HTML.

  ```bash
  grep -n 'counterwithin{chapter}{part}' preamble.tex
  grep -o -m1 -E 'theorem-title"><strong>Problema [0-9]+\.1\b' _book/02_problemes/P2.html   # …Problema 11.1 (0e5431d)
  pdftotext _book/Estructura-de-computadors.pdf - | grep -c -E '^Problema 2\.1\b'           # 1: el de P2 (després de make render-complet)
  ```

- **PDF: capçaleres i títols sols al peu de la pàgina** (observació de Claude Code, 2026-10-13; l'usuari demana estendre-ho al text en general, 2026-10-14). La capçalera d'un bloc de codi (el nom del fitxer, o «Codi 2.3: …» als llistats `#lst-`) es queda sola al final d'una pàgina i el codi comença a la següent: **40 pàgines** del PDF de `9e53096` (l'ordre de sota). Passa des de D-69: `preamble.tex` hi posa `\nopagebreak`, que LaTeX no garanteix, i dins dels callouts (`tcolorbox` partible) encara menys. Proposta per al codi: un `\needspace` (paquet `needspace`) a l'inici de `ec@codelisting`, que demani la capçalera i unes quantes línies de codi a la mateixa pàgina; dins dels callouts cal provar-ho a part. **Extensiu al text en general**: el mateix per a tot el que presenta el que el segueix i no se n'hauria de separar (títols de secció i de callout, peus de taula a dalt, i paràgrafs que acaben amb dos punts davant d'un bloc, una fórmula o una llista): primer mesurar-ho al PDF, com aquí, i després triar el mecanisme. Un cop resolt, la mesura pot passar a ser una comprovació de `make comprova-tot` ([D-121](24_specs/registre_de_decisions.md#d-121)). No toca A1–A8: és de `preamble.tex`.

  ```bash
  python3 - <<'EOF'   # pàgines del PDF que acaben amb la capçalera d'un bloc de codi: 40 (2026-10-14), després de make render-complet
  import re,subprocess
  t=open('Estructura-de-computadors.tex').read()
  n={x.replace('\\_','_') for x in re.findall(r'\\(?:caption\{(?:\\label\{[^}]*\})?|ecfitxer\{)\\texttt\{([^}]*)\}',t)}
  for i,p in enumerate(subprocess.run(['pdftotext','-layout','_book/Estructura-de-computadors.pdf','-'],capture_output=True,text=True).stdout.split('\f'),1):
      l=[x.strip() for x in p.splitlines() if x.strip()]
      if len(l)>1 and (l[-2] if l[-1].isdigit() else l[-1]) in n: print(i)
  EOF
  ```

### Eines

- **Workflows de GitHub: validar-ne el YAML a `comprova.py`** (petició de l'usuari, 2026-10-14, en corregir un `- name:` de `.github/workflows/publish.yml` que trencava el YAML i aturava la publicació). **Valoració de Claude Code**: no cal posar cometes als 20 `name:` (13 de `publish.yml` i 7 de `comprova.yml`), perquè el risc no és dels `name:` sinó de qualsevol valor sense cometes amb «: » o « #» (també un `run:`); el que ho evita és una comprovació, i avui `.github/` és de nivell 0 i res no en mira la sintaxi. **Proposta**: que la comprovació «Eines» de `comprova.py` validi el YAML dels `.github/workflows/*.yml` canviats (`yaml.safe_load`; «omesa» si no hi ha PyYAML, com les altres eines externes), amb la seva bateria d'autoproves (un workflow vàlid, i un amb un «: » en un valor sense cometes). Sessió curta (Sonnet, effort baix o mitjà).

  ```bash
  python3 -c "import glob, yaml; [yaml.safe_load(open(f)) for f in glob.glob('.github/workflows/*.yml')]; print('vàlid')"   # vàlid (2026-10-14)
  ```

---

## Llarg termini

Tasques sense data ni urgència.

- **Equacions: reavaluar MathML quan Quarto adopti MathJax 4**, que parteix les línies sol. La decisió de mantenir MathJax 3, amb el perquè, és a [D-126](24_specs/registre_de_decisions.md#d-126).

- **Les formes catalanes de les expansions de sigles que avui només són en anglès** (petició de l'usuari, 2026-10-14; [D-118](24_specs/registre_de_decisions.md#d-118)). El format únic de l'expansió admet «forma catalana (*expansió anglesa*, SIGLA)», però les sigles de `[sigles]` de `24_specs/termes.toml` només tenen la forma catalana que el text ja feia servir. N'hi ha 28 amb només l'expansió anglesa: 13 són noms propis (ARM, ASCII, ELF, GCC, HTML, IEC, IEEE, ISO, JRE, MARS, MIPS, POSIX i RARS), que es queden en anglès, i les altres 15 en poden tenir una de catalana segons les fonts lèxiques de [D-116](24_specs/registre_de_decisions.md#d-116): ABI, AMAT (l'equivalent anglès de TAM: potser es queda així), AMO, API, CISC, CMOS, FIFO, LRU, MRU, NaN, RAM, RISC, ROM, TLB i ULP. Per a cadascuna: la consulta de les fonts, el camp `ca` a `termes.toml` i, si n'hi ha forma, l'expansió del text, on la comprovació de les sigles (`25_scripts/sigles.py`) la demanarà. Afecta A1–A8: s'ha de coordinar amb els equips (D-65).

  ```bash
  python3 -c "import tomllib; d=tomllib.load(open('24_specs/termes.toml','rb'))['sigles']; l=sorted(s for s,e in d.items() if e.get('en') and not e.get('ca')); print(len(l), *l)"   # 28 (2026-10-14)
  ```
