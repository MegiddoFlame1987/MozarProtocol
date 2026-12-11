# Mazor Protocol — plan redakcji

Stan wyjściowy: 43 543 słowa, prolog + 35 rozdziałów, 5 części, wersja scalona liniowa.
Cel: zredagowany draft w formacie do czytania i do odsłuchu.

---

## Krok 0 — Setup projektu (15 minut, raz)

Nowy projekt, nie okno. Do wiedzy projektu wgrywasz raz:

| Plik | Po co |
|---|---|
| `MAZOR_PROTOCOL_SCALONA_WERSJA_PL.docx` | wersja liniowa, źródło prawdy o chronologii |
| kanon świata / chronologia | żeby nie podważać ustaleń |
| notatki redakcyjne | jeśli istnieją |

Skill: tylko `mazor-redakcja`. Nie dodawaj Human Scope ani innych ogólnych skilli
od pisania. Ich reguły są liczone na angielskiej prozie wydanej i będą się bić
z progami policzonymi na twoim maszynopisie.

Wersji przemieszanej nie tworzysz. Kolejność czytania powstaje jako osobny
dokument w kroku 2, nie przez przestawianie rozdziałów w pliku.

---

## Krok 1 — Reguła głosu (jedna sesja)

Do zrobienia zanim ruszysz rozdziały, bo bez tego skill będzie oznaczał
najlepsze fragmenty jako usterki.

Docelowa mieszanka: 35% Lem, 35% Sanderson, 30% własny głos.

Problem do rozstrzygnięcia: Lem nazywa sens wprost, regularnie i świadomie.
To dokładnie ta cecha, którą StoryScope liczy jako sygnał AI, i którą skill
oznacza alarmem powyżej 3,0 na 1000 słów. Trzydzieści pięć procent Lema to
świadoma zgoda na wysoki wynik w tej osi.

**Co wnosisz do sesji:** dwa fragmenty książki, w których narrator mówi wprost
i chcesz, żeby zostało.

**Co powstaje:** sekcja 7 skilla z regułą podziału — gdzie narratorowi wolno
mówić wprost, a gdzie ma milczeć. Nowa wersja `.skill` do wgrania.

Drugie ustalenie z tej samej sesji: 30% własnego głosu to za mało. Lem
i Sanderson mają być zapożyczeniem konstrukcyjnym, nie składnikiem głosu.
Do przemyślenia przed sesją, nie do przeklepania.

---

## Krok 2 — Mapa montażu (jedna sesja)

Masz siedem zdań powtórzonych w odległych rozdziałach. To gotowe kotwice.

| Zdanie | Rozdziały | Dystans |
|---|---|---|
| „Na południowym zachodzie coś jest" | 10 → 34 | 24 |
| „Coś tu jest nierozstrzygnięte, dopóki go nie dotknę" | 6 → 22 | 16 |
| „Nie wykryto… niezgodności" | 12 → 22 | 10 |
| „Thren zapisał to zdanie" | 17 → 25 | 8 |
| „Więc oddano to komuś, kto nadąży" | 3 → 8 | 5 |
| „Czy jest jakieś pytanie…" | 3 → 13 | 10 |
| „Zawiesiła palce nad klawiaturą" | 2 → 11 | 9 |

Przy każdej parze jedna decyzja: druga część **reinterpretuje** pierwszą
czy tylko ją **przypomina**. Reinterpretacja wymaga dystansu 8–14 rozdziałów.
Poniżej 6 brzmi jak powtórka, powyżej 20 czytelnik nie pamięta.

Z tych decyzji wychodzi kolejność czytania. Przeplot Ziemia/Mars ułoży się sam,
bo pary i tak leżą po obu stronach.

**Co powstaje:** dokument `mapa-montazu.md` — kolejność rozdziałów w czytaniu,
osobno od chronologii.

---

## Krok 3 — Mapa oddechu (ta sama sesja co krok 2)

Scena trwa u ciebie 94–283 słowa, mediana 150, przez wszystkie 35 rozdziałów.
Rytm jest stały, więc czytelnik nie czuje przyspieszenia.

Wybierasz **pięć** scen, po jednej na część, które dostają 400+ słów bez przerwy.
Nie więcej niż pięć, inaczej nowy rytm stanie się tak samo równy jak stary.

**Co powstaje:** lista pięciu scen dopisana do mapy.

---

## Krok 4 — Redakcja rozdziałowa (8–10 sesji)

Dopiero teraz. Trzy do czterech rozdziałów na sesję, w kolejności części.

Pętla na rozdział:

1. Skill uruchamia `metryki.py`, daje liczby
2. Ja czytam i oceniam trzy osie, których skrypt nie policzy: wybór bohatera,
   funkcja dialogu, eskalacja
3. Tabela sześciu osi ze statusem
4. Maksymalnie trzy rzeczy do zrobienia, każda z numerem sceny
5. Ty decydujesz, co wchodzi
6. Dopiero po twojej decyzji przepisuję fragmenty

Zasada: nie przepisuję rozdziału bez wyraźnej prośby.

Podział na sesje wg części:

| Sesja | Rozdziały | Słowa |
|---|---|---|
| 1–3 | cz. I, 1–9 | ~10 400 |
| 4–6 | cz. II, 10–17 | ~11 600 |
| 7–8 | cz. III, 18–25 | ~9 800 |
| 9 | cz. IV, 26–29 | ~4 900 |
| 10 | cz. V, 30–35 | ~5 950 |

Rozdział 35 ma pierwszeństwo mimo kolejności. Trzy zdania o wypadkowości
i o znaczeniu przychodzącym po fakcie schodzą, zostaje obraz aluminium.
To jedyna zmiana, przy której jestem pewny, że tekst zyska.

---

## Krok 5 — Przejście kontrolne (jedna sesja)

Po całości, na scalonym tekście:

- `metryki.py --all` ponownie, porównanie z kalibracją wyjściową
- sprawdzenie, czy łuk dialogu nadal rośnie między częściami (to był atut,
  łatwo go zepsuć przy redakcji scena po scenie)
- sprawdzenie, czy pięć długich scen faktycznie odstaje od reszty
- czy siedem par refrenów działa w nowej kolejności

---

## Krok 6 — Wersja do czytania i odsłuchu

Redakcja idzie w markdown, konwersja na końcu.

| Format | Do czego | Jak |
|---|---|---|
| `.docx` | czytanie, dalsze poprawki | z markdown |
| `.epub` | czytnik, telefon | z markdown |
| odsłuch | w drodze, w pracy | Word: Czytaj na głos. iOS: Powiedz ekran. Edge: Read Aloud |

Odsłuch jest osobnym narzędziem redakcyjnym, nie tylko wygodą. Słuchem
wychwycisz równy rytm scen szybciej niż wzrokiem. Warto przesłuchać część I
po redakcji i porównać wrażenie z wersją sprzed.

Jeśli chcesz lepszy głos niż systemowy, ElevenLabs czyta polski przyzwoicie
i przyjmuje epub. To zewnętrzny koszt, nie robię tego tutaj.

---

## Skala

Kroki 1–3: trzy sesje.
Krok 4: osiem do dziesięciu sesji.
Kroki 5–6: dwie sesje.

Razem trzynaście do piętnastu sesji. Przy dwóch tygodniowo to około dwóch
miesięcy. Nie da się tego skrócić bez rezygnacji z kroku 4, a krok 4 jest
całą robotą.
