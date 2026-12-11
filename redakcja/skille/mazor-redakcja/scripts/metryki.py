#!/usr/bin/env python3
"""Metryki strukturalne rozdzialu "Mazor Protocol".

Uzycie:
    python3 metryki.py rozdzial.md
    python3 metryki.py ksiazka.md --all     # wszystkie rozdzialy naraz

Wejscie: tekst w markdown lub czysty txt. Przerwy scen jako "* * *".
Skrypt liczy tylko to, co da sie policzyc. Osie 5 i 6 (wybor, eskalacja)
ocenia czlowiek albo model po przeczytaniu.
"""
import re
import sys
import statistics

# progi skalibrowane na maszynopisie, wrzesien 2026
PROG_SENTENCJA = 3.0      # uogolnien na 1000 slow
SCENA_MIN, SCENA_MAX = 94, 283
DIALOG_CZESCI = {1: 7, 2: 12, 3: 32, 4: 27, 5: 53}  # srednia % wg czesci

ABSTRAKT = (r'znaczen|różnic|prawd[aęy]|wyb[oó]r|cena|cen[ąy]|koszt|zgod|'
            r'wolnoś|kontrol|pamięć|strach|sens|intencj|przyczyn|zaufan|'
            r'władz|nadziej|obietnic|win[ay]|lojaln|odpowiedzialn|świadom|'
            r'człowiecz|ludzk')
ORZEKA = r'\b(nie )?(oznacza|oznaczał|znaczy|było|jest|bywa|przychodz|polega|sprowadza)'

# podmioty-pojecia: zdanie zaczynajace sie od abstraktu (regula glosu, warunek 1)
PODMIOT_ABSTR = {
    'znaczenie', 'znaczenia', 'sens', 'sensu', 'prawda', 'prawdy', 'prawdą',
    'wypadkowość', 'wypadkowości', 'różnica', 'różnicę', 'różnicy', 'wolność',
    'wolności', 'odpowiedzialność', 'świadomość', 'pamięć', 'intencja',
    'przyczyna', 'zaufanie', 'nadzieja', 'ludzkość', 'człowieczeństwo',
}

# kotwice: cyfra, nazwa wlasna albo rzecz namacalna (regula glosu, warunek 2)
KONKRET = (r'\d|\b[A-ZŁŚŻŹĆĘÓĄŃ][a-ząćęłńóśźż]{2,}|'
           r'\b(ciał|ręk|terminal|ekran|stół|stol|pył|aluminium|obudow|kadłub|'
           r'drzwi|okno|kombinezon|palc|twarz|krok|metr|sekund|minut|godzin|dzień|'
           r'rok|lat|procent|milion)')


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


def sentencja(p):
    """Uogolnienie narratorskie: bez nazwy wlasnej, abstrakt + orzekanie."""
    if p.startswith('—') or p.startswith('„'):
        return False
    w = p.split()
    if not 4 <= len(w) <= 28:
        return False
    if re.search(r'\b[A-ZŁŚŻŹĆĘÓĄŃ][a-ząćęłńóśźż]{2,}', p[1:]):
        return False
    return bool(re.search(ABSTRAKT, p, re.I) and re.search(ORZEKA, p, re.I))


def lamie_regule_glosu(p):
    """Warunek 1 + 2 reguly glosu: pojecie w podmiocie i zadnej kotwicy."""
    if p.startswith('—') or p.startswith('„'):
        return False
    pierwsze = re.sub(r'[^a-ząćęłńóśźż]', '', p.split()[0].lower())
    if pierwsze not in PODMIOT_ABSTR:
        return False
    return not re.search(KONKRET, p[1:])


def analizuj(tekst, nazwa='rozdział'):
    aps = akapity(tekst)
    proza = [p for p in aps if not jest_przerwa(p)]
    slowa = sum(len(p.split()) for p in proza)
    if slowa < 50:
        return None

    # sceny
    sceny, biezaca = [], 0
    for p in aps:
        if jest_przerwa(p):
            if biezaca:
                sceny.append(biezaca)
            biezaca = 0
        else:
            biezaca += len(p.split())
    if biezaca:
        sceny.append(biezaca)

    # dialog
    kwestie = [p for p in proza if p.startswith('—') or p.startswith('„')]
    dial = 100 * sum(len(p.split()) for p in kwestie) / slowa

    # sentencje
    sent = [p for p in proza if sentencja(p)]
    gest = 1000 * len(sent) / slowa

    # regula glosu
    glos = [p for p in proza if lamie_regule_glosu(p)]

    # sasiedztwo: trzy uogolnienia pod rzad
    ciagi, biez = 0, 0
    for p in proza:
        if sentencja(p) or lamie_regule_glosu(p):
            biez += 1
            if biez == 3:
                ciagi += 1
        else:
            biez = 0

    # czas
    skoki = len(re.findall(r'\b(lat[ao]? (temu|wcześniej)|kiedyś|dawniej|'
                           r'przed (laty|rokiem)|wtedy, gdy|pamiętał[aei]?)\b',
                           tekst, re.I))

    return {'nazwa': nazwa, 'slowa': slowa, 'sceny': sceny, 'dial': dial,
            'gest': gest, 'sent': sent, 'skoki': skoki,
            'glos': glos, 'ciagi': ciagi}


def raport(r):
    print(f"\n{'=' * 58}\n{r['nazwa']}\n{'=' * 58}")
    print(f"  slow: {r['slowa']}   scen: {len(r['sceny'])}")

    s = r['sceny']
    if s:
        rozstep = f"{min(s)}-{max(s)}"
        waska = max(s) - min(s) < 110 and len(s) >= 4 and r['slowa'] >= 500
        print(f"  oddech sceny: {rozstep} slow (mediana {statistics.median(s):.0f})"
              f"{'   [ALARM: rowny rytm, zadna scena nie oddycha]' if waska else ''}")

    print(f"  dialog: {r['dial']:.1f}%")
    stan = 'ALARM' if r['gest'] > PROG_SENTENCJA else 'ok'
    print(f"  sentencje narratorskie: {len(r['sent'])} = {r['gest']:.1f}/1000 slow"
          f"   [prog {PROG_SENTENCJA}, {stan}]")
    print(f"  sygnaly przeskoku w czasie: {r['skoki']}"
          f"{'   [ALARM: rozdzial bez skoku]' if r['skoki'] == 0 else ''}")

    print(f"  lamie regule glosu: {len(r['glos'])}"
          f"{'   [ALARM: pojecie w podmiocie, brak kotwicy]' if r['glos'] else ''}")
    print(f"  trzy uogolnienia pod rzad: {r['ciagi']}"
          f"{'   [ALARM: limit sasiedztwa]' if r['ciagi'] else ''}")

    if r['sent'] or r['glos']:
        print("\n  kandydaci do skreslenia:")
        for p in dict.fromkeys(r['sent'] + r['glos']):
            znak = '!!' if p in r['glos'] else '  '
            print(f"    {znak} {p[:100]}")

    print("\n  do oceny czlowieka: wybor bohatera (koszt po obu stronach?), "
          "eskalacja (stawka na koncu inna niz na poczatku?)")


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
                raport(r)
    else:
        r = analizuj(tekst, sys.argv[1])
        if r:
            raport(r)
        else:
            print("Za krotki fragment.")


if __name__ == '__main__':
    main()
