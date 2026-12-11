#!/usr/bin/env python3
"""Metryki rytmu prozy rozdzialu "Mazor Protocol" (przystanek 2: flow i twarz).

Uzycie:
    python3 rytm.py rozdzial.md
    python3 rytm.py ksiazka.md --all     # wszystkie rozdzialy naraz

Wejscie: markdown lub txt, przerwy scen jako "* * *".
Skrypt liczy kwadratowosc (jak posiekany jest tekst) i gestosc wnetrza
(ile razy EVA czegos chce, czuje, boi sie). Czy sklejenie zdan poprawia
czytanie, ocenia czlowiek po przeczytaniu na glos.
"""
import re
import statistics
import sys

# cele przystanku, wyprowadzone z maszynopisu SCALONA (patrz references/kalibracja-rytmu.md)
# mediana ksiazki: 70% / 8 / 43% / 1,6 - czyli stan, na ktory czytelnik powiedzial "kwadratowo"
PROG_JEDNOZDANIOWE = 50      # % akapitow jednozdaniowych; cel po przejsciu
PROG_CIAG = 4                # najdluzszy ciag akapitow jednozdaniowych; cel
PROG_KROTKIE = 30            # % zdan do 6 slow; cel
PROG_WNETRZE_MARS = 3.0      # czasowniki chcenia/czucia na 1000 slow, tylko rozdzialy marsjanskie; cel

WNETRZE = re.compile(
    r'\b(chcia[lł][ao]?|chce|wola[lł][ao]?|ba[lł][ao]? się|poczu[lł][ao]?|czu[lł][ao]?|'
    r'pomyśla[lł][ao]?|zrozumia[lł][ao]?|tęskni|ulg[aęi]|wstyd|złoś|wściek|'
    r'zaśmia[lł][ao]?|płak|łz[yа]|drża|serce)', re.I)

TO_BYLO = re.compile(r'^(To (nie )?(był[ao]?|jest|był[ao]by)|Nie był[ao]? w tym|Nie chodzi[lł]o)', re.I)


def akapity(tekst):
    out = []
    for linia in tekst.split('\n'):
        s = linia.strip()
        if not s or s.startswith('#'):
            continue
        out.append(s)
    return out


def jest_przerwa(s):
    return re.fullmatch(r'\\?\*\s*\\?\*\s*\\?\*|\*\*\*|---', s) is not None


def zdania(p):
    p = re.sub(r'[*_]', '', p)
    czesci = re.split(r'(?<=[.!?…])\s+(?=[„A-ZŁŚŻŹĆĘÓĄŃ—*(])', p)
    return [z for z in czesci if z.strip()]


def analizuj(tekst, nazwa='rozdział'):
    aps = [p for p in akapity(tekst) if not jest_przerwa(p)]
    slowa = sum(len(p.split()) for p in aps)
    if slowa < 50:
        return None

    proza = [p for p in aps if not (p.startswith('—') or p.startswith('„'))]
    zd_na_akapit = [len(zdania(p)) for p in proza]
    jedno = [n == 1 for n in zd_na_akapit]
    pct_jedno = 100 * sum(jedno) / len(jedno)

    ciag, najdl = 0, 0
    for j in jedno:
        ciag = ciag + 1 if j else 0
        najdl = max(najdl, ciag)

    wszystkie = [z for p in proza for z in zdania(p)]
    dlug = [len(z.split()) for z in wszystkie]
    pct_krotkie = 100 * sum(d <= 6 for d in dlug) / len(dlug)

    nie = 100 * sum(p.startswith('Nie ') for p in proza) / len(proza)
    to_bylo = sum(bool(TO_BYLO.match(p)) for p in proza)
    wnetrze = 1000 * len(WNETRZE.findall(' '.join(proza))) / slowa

    return {'nazwa': nazwa, 'slowa': slowa, 'akapity': len(proza),
            'pct_jedno': pct_jedno, 'najdl': najdl,
            'med_zd': statistics.median(dlug), 'pct_krotkie': pct_krotkie,
            'nie': nie, 'to_bylo': to_bylo, 'wnetrze': wnetrze}


def raport(r, mars=None):
    print(f"\n{'=' * 58}\n{r['nazwa']}\n{'=' * 58}")
    print(f"  slow: {r['slowa']}   akapitow prozy: {r['akapity']}")
    a = '   [powyzej celu: posiekane]' if r['pct_jedno'] > PROG_JEDNOZDANIOWE else ''
    print(f"  akapity jednozdaniowe: {r['pct_jedno']:.0f}%   [cel {PROG_JEDNOZDANIOWE}]{a}")
    a = '   [powyzej celu: ciag bez oddechu]' if r['najdl'] > PROG_CIAG else ''
    print(f"  najdluzszy ciag jednozdaniowych: {r['najdl']}   [cel {PROG_CIAG}]{a}")
    a = '   [powyzej celu: staccato]' if r['pct_krotkie'] > PROG_KROTKIE else ''
    print(f"  mediana zdania: {r['med_zd']:.0f} slow   zdania do 6 slow: {r['pct_krotkie']:.0f}%{a}")
    print(f"  akapity od 'Nie ': {r['nie']:.0f}%   komentarz 'To bylo / Nie chodzilo': {r['to_bylo']}")
    a = ''
    if mars and r['wnetrze'] < PROG_WNETRZE_MARS:
        a = '   [ponizej celu: EVA niczego nie chce w tym rozdziale]'
    print(f"  wnetrze (chce/czuje/boi sie) na 1000 slow: {r['wnetrze']:.1f}{a}")
    print("\n  do oceny czlowieka: czytanie na glos; czy w kazdej scenie wiadomo,"
          " czego EVA chce teraz, cialem; czy emocja idzie przez cialo i wybor, nie przez nazwe")


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    tekst = open(sys.argv[1], encoding='utf-8').read()
    if '--all' in sys.argv:
        czesci = re.split(r'^## \*\*(?=PROLOG|Rozdział)', tekst, flags=re.M)
        for c in czesci[1:]:
            tytul = c.split('**')[0].strip()
            r = analizuj(c, tytul)
            if r:
                raport(r, mars=bool(re.search(r'\*Dzie[ńn]|\*Dni ', c[:300])))
    else:
        r = analizuj(tekst, sys.argv[1])
        if r:
            raport(r, mars='--mars' in sys.argv)
        else:
            print("Za krotki fragment.")


if __name__ == '__main__':
    main()
