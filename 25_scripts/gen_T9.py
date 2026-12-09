#!/usr/bin/env python3
"""
gen_T9.py — Genera les figures de T9 (A9): excepcions i interrupcions.

    python3 25_scripts/gen_T9.py [--output-dir 22_figs_originals] [--comprova]

Escriu els SVG natius de T9 a `22_figs_originals/`, un per figura d'A9:

- `A9_cami_dades_excepcions.svg` (`#fig-cami-dades-excepcions`): el PC, el seu
  multiplexor d'entrada i els registres que el mecanisme d'excepcions hi
  afegeix (`mepc`, `mtvec`, `mcause` i `mstatus`), amb els cinc passos de
  `#sec-ei-flux-hardware-accions`. És la figura del camí de dades del tema 8
  antic, reduïda al que envolta el PC: el llibre no té cap camí de dades sencer.

Colors (`24_specs/svg.md §10`): en blau, el que s'afegeix per a les excepcions,
com a la figura antiga; en neutre, la resta. Les primitives `cami`, `cel` i
`linies` són les de `gen_T8.py`.

Model (a) de `24_specs/svg.md §17`: el font versionat és l'SVG, i aquest script
el regenera; `--comprova` el compara amb el versionat sense escriure res.
"""
import argparse
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figlib  # noqa: E402
from figlib import t, svg  # noqa: E402
from gen_T8 import cami, cel, linies, INK, GRIS, NEUTRE, P1_F, P1_S  # noqa: E402

CSR_F, CSR_S = P1_F, P1_S        # afegit per al tractament d'excepcions


def pas(x, y, n):
    """Número d'un pas de #sec-ei-flux-hardware-accions, dins d'un cercle."""
    return (f'<circle cx="{x}" cy="{y}" r="8" fill="#ffffff" stroke="{CSR_S}" stroke-width="1.2"/>'
            + t(x, y + 3.5, str(n), 10, CSR_S, bold=True))


def csr(x, y, nom, w=76, h=26):
    return cel(x, y, w, h, CSR_F, CSR_S, nom, CSR_S, 12)


def cami_dades():
    o = []
    lin = figlib.line
    YP = 140                                   # altura del PC i de la sortida del multiplexor
    XM = 250                                   # multiplexor d'entrada del PC
    ent = [80, 120, 160, 200]                  # entrades: PC + 4, salt, mtvec i mepc
    # Entrada 1: PC + 4. Del PC al sumador, i del sumador al multiplexor, per dalt.
    o.append(lin([(400, YP), (400, 62), (440, 62)]))
    o.append(lin([(430, 48), (440, 48)]))
    o.append(t(424, 52, '4', 11, INK, 'end', mono=True))
    o.append(cami([(480, 55), (500, 55), (500, 24), (222, 24), (222, ent[0]), (XM - 2, ent[0])], INK, 1.5))
    o.append(t(360, 18, 'PC + 4', 10, GRIS))
    # Entrada 2: l'adreça d'un salt, de la resta del camí de dades.
    o.append(cami([(130, ent[1]), (XM - 2, ent[1])], INK, 1.5))
    o.append(linies(124, ent[1], [('adreça de salt', 10, INK), ('(instruccions de salt)', 9, GRIS)], 10)
             .replace('text-anchor="middle"', 'text-anchor="end"'))
    # Entrades 3 i 4: mtvec (pas 5) i mepc (mret).
    o.append(cami([(206, ent[2]), (XM - 2, ent[2])], CSR_S, 1.5))
    o.append(cami([(206, ent[3]), (XM - 2, ent[3])], CSR_S, 1.5))
    o.append(linies(124, ent[2], [("adreça de l'RSE", 10, INK), ('(excepció o interrupció)', 9, GRIS)], 10)
             .replace('text-anchor="middle"', 'text-anchor="end"'))
    o.append(linies(124, ent[3], [('adreça de retorn', 10, INK), ('(instrucció mret)', 9, GRIS)], 10)
             .replace('text-anchor="middle"', 'text-anchor="end"'))
    # Pas 1: el PC es desa a mepc.
    o.append(cami([(430, YP), (430, 262), (168, 262), (168, ent[3] + 15)], CSR_S, 1.5))
    o.append(t(300, 256, 'desa el PC', 10, CSR_S))
    # Sortida del PC, cap a la resta del camí de dades.
    o.append(cami([(370, YP), (650, YP)], INK, 1.5))
    o.append(figlib.dot(400, YP))
    o.append(figlib.dot(430, YP, CSR_S))
    o.append(t(545, YP - 8, 'adreça de la instrucció', 10, INK))
    o.append(t(545, YP + 14, "(cap a la memòria d'instruccions)", 9, GRIS))
    # Multiplexor, PC i sumador.
    o.append(cami([(XM + 24, YP), (308, YP)], INK, 1.5))
    o.append(f'<path d="M{XM},56 L{XM + 24},76 L{XM + 24},204 L{XM},224 z" fill="{NEUTRE}" stroke="{INK}" stroke-width="1.5"/>')
    o.append(cel(310, YP - 30, 60, 60, NEUTRE, INK, 'PC', INK, 13, mono=False, sw=1.5))
    o.append(cel(440, 40, 40, 30, NEUTRE, INK, '+', INK, 14, mono=False, sw=1.5))
    o.append(lin([(XM + 12, 44), (XM + 12, 65)], GRIS, 1))
    o.append(t(XM + 18, 46, 'selecció', 9, GRIS, 'start', italic=True))
    # Registres de control i estat.
    o.append(csr(130, ent[2] - 13, 'mtvec'))
    o.append(csr(130, ent[3] - 13, 'mepc'))
    o.append(csr(472, 184, 'mcause'))
    o.append(csr(572, 184, 'mstatus'))
    # Unitat de control: escriu la causa i l'estat (passos 2 a 4) i governa el multiplexor.
    o.append(cami([(510, 248), (510, 212)], CSR_S, 1.5))
    o.append(cami([(610, 248), (610, 212)], CSR_S, 1.5))
    o.append(cel(472, 248, 176, 30, NEUTRE, GRIS, 'Unitat de control', INK, 11, mono=False))
    o.append(t(510, 178, 'causa', 9, GRIS))
    o.append(t(610, 178, 'MIE, MPIE i MPP', 9, GRIS))
    # Els passos de #sec-ei-flux-hardware-accions.
    o.append(pas(250, 262, 1))
    o.append(pas(510, 230, 2))
    o.append(pas(600, 230, 3))
    o.append(pas(620, 230, 4))
    o.append(pas(228, ent[2], 5))
    # Llegenda.
    o.append(f'<rect x="20" y="287" width="14" height="11" fill="{CSR_F}" stroke="{CSR_S}" stroke-width="1"/>')
    o.append(t(40, 296, "Afegit per al tractament d'excepcions i interrupcions", 10, GRIS, 'start'))
    return svg(680, 310, "El PC i els registres del mecanisme d'excepcions",
               "Esquema del maquinari que envolta el PC. Al centre, el registre PC, que dona l'adreça de la "
               "instrucció a la memòria d'instruccions. A la seva esquerra, un multiplexor en tria el valor "
               "següent entre quatre entrades: PC + 4, que calcula un sumador; l'adreça d'un salt; el registre "
               "mtvec, l'adreça de l'RSE, que es tria en una excepció o interrupció; i el registre mepc, l'adreça "
               "de retorn, que es tria amb la instrucció mret. En blau, el que s'afegeix per a les excepcions: "
               "mtvec, mepc, un camí que desa el PC a mepc, i els registres mcause i mstatus, que escriu la "
               "unitat de control amb la causa i amb els camps MIE, MPIE i MPP. Uns números encerclats marquen "
               "els cinc passos del maquinari: 1, el PC es desa a mepc; 2, la causa s'escriu a mcause; 3 i 4, "
               "s'actualitza mstatus; 5, mtvec passa al PC.", o)


FIGURES = {
    'A9_cami_dades_excepcions.svg': cami_dades,
}


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[1])
    ap.add_argument('--output-dir', default='22_figs_originals')
    ap.add_argument('--comprova', action='store_true', help='compara amb els SVG versionats; no escriu res')
    args = ap.parse_args()
    dif = 0
    for nom, fig in FIGURES.items():
        ruta = os.path.join(args.output_dir, nom)
        contingut = fig()
        if args.comprova:
            actual = open(ruta, encoding='utf-8').read() if os.path.exists(ruta) else None
            if actual != contingut:
                print(f'[gen-T9] DIFEREIX: {ruta}', file=sys.stderr)
                dif += 1
            continue
        with open(ruta, 'w', encoding='utf-8') as f:
            f.write(contingut)
        print(f'[gen-T9] {ruta}')
    sys.exit(1 if dif else 0)


if __name__ == '__main__':
    main()
