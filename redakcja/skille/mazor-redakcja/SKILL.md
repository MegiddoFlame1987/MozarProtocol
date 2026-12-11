---
name: mazor-redakcja
description: Diagnostyka redakcyjna rozdziałów powieści "Mazor Protocol" Norberta Mazura. Sprawdza rozdział na sześciu osiach struktury narracyjnej z pracy StoryScope (arXiv 2604.03136) wobec progów skalibrowanych na rzeczywistym maszynopisie, nie wobec norm ogólnych. Użyj zawsze, gdy użytkownik podsyła rozdział, scenę albo fragment "Mazor Protocol" do oceny, redakcji, sprawdzenia, opinii albo pyta "czy to działa", "co tu nie gra", "czy nie jest zbyt gładkie". Użyj też przy pisaniu nowych scen do tej powieści. Nie używaj do innych tekstów.
compatibility: python3, bez zewnętrznych bibliotek
---

# Mazor Protocol — diagnostyka redakcyjna

## Do czego to służy

To narzędzie diagnostyczne, nie generator. Powieść jest napisana (43 543 słowa,
35 rozdziałów plus prolog, stan wrzesień 2026). Zadanie: wskazać miejsca, gdzie
struktura jest zbyt uporządkowana, i zostawić decyzję autorowi.

**Nigdy nie przepisuj rozdziału bez wyraźnej prośby.** Diagnoza, potem propozycja,
potem dopiero tekst.

## Zasada nadrzędna: progi, nie zakazy

Praca StoryScope mierzyła średnie z 61 608 opowiadań. Ludzie też nazywają morał
wprost, w 52% przypadków. Reguła „nigdy nie nazywaj sensu" przestrzeliwuje bazę
ludzką o połowę i psuje tekst.

Dlatego każda oś ma **próg wzięty z tej książki**, nie z pracy. Jeśli rozdział
mieści się w rozkładzie pozostałych 35, jest w porządku, choćby łamał którąś
z reguł z filmiku na LinkedIn.

Cechy StoryScope były dobierane pod rozróżnianie autorstwa, nie pod jakość prozy.
Optymalizacja pod ominięcie detektora to nie to samo co lepsza książka. Traktuj
wyniki jako miejsca do obejrzenia, nie jako listę usterek.

## Procedura

1. Uruchom `scripts/metryki.py` na rozdziale. Daje liczby mechaniczne.
2. Przeczytaj rozdział i oceń trzy osie, których skrypt nie policzy:
   niejednoznaczność wyboru, funkcja dialogu, eskalacja.
3. Zbuduj tabelę wyników.
4. Wskaż maksymalnie trzy rzeczy do zrobienia. Nie więcej.

## Sześć osi i progi z maszynopisu

| Oś | Miara | Norma książki | Alarm |
|---|---|---|---|
| Sentencja narratorska | uogólnienia /1000 słów | mediana 1,2 | powyżej 3,0 |
| Oddech sceny | słowa między `* * *` | 94–283 | wszystkie sceny 100–200 |
| Dialog | % słów w kwestiach | rośnie: cz. I ~7%, cz. V ~53% | odstaje od swojej części o 25 pkt |
| Czas | analepsy, elipsy | licznik dni rosnący, 1 realna analepsa | rozdział bez żadnego skoku |
| Wybór bohatera | koszt po obu stronach | — | wybór ma jedną dobrą opcję |
| Eskalacja | zmiana stawki w rozdziale | — | stawka na końcu równa tej z początku |

### 1. Sentencja narratorska

Najmocniejsza cecha z pracy: AI nazywa sens wprost w 77% opowiadań, ludzie w 52%.

Szukaj akapitów, które są uogólnieniem bez konkretu: brak nazwy własnej, brak
przedmiotu, czasownik w trybie orzekającym o świecie. Wzorzec w tej książce:
„X nie oznaczało Y. Oznaczało Z."

Ta konstrukcja jest w książce świadomym chwytem i miejscami działa. Problem
zaczyna się, gdy pada dwa razy w jednej scenie albo gdy tuż po niej stoi obraz,
który mówił to samo lepiej. Wtedy obraz wygrywa, zdanie schodzi.

Skrypt liczy tylko wąską definicję: uogólnienie z czasownikiem orzekającym
o świecie. Przy szerszym liczeniu (każdy akapit abstrakcyjny bez konkretu)
najgęstsze są rozdziały 15 (4,4), 23 (3,9), 29 (3,4), 34 (3,1) i 9 (3,0). Te
cztery obejrzyj ręcznie, skrypt ich nie wyłapie.

Najwięcej sentencji w wąskim sensie ma rozdział 35, tuż przed końcowym obrazem.

### 2. Oddech sceny

Scena w tej książce trwa od 94 do 283 słów, mediana około 150. Liczba przerw
rośnie z długością rozdziału (r = 0,76), więc to nie szablon. Ale rozstęp jest
wąski: żaden rozdział nie oddycha dłużej.

To odpowiada tellowi przypisanemu w pracy Claude'owi: płaska eskalacja zdarzeń.
Rytm jest stały, więc czytelnik nie czuje przyspieszenia.

Pytanie do rozdziału: która scena zasługuje na 400 słów bez przerwy? Jeśli żadna,
rozdział jest równo rozłożony i prawdopodobnie zbyt równo.

### 3. Dialog

Tu książka wypada dobrze. Rozkład od 0% do 73% i rosnący łuk między częściami to
sygnał ludzki, bo AI trzyma dialog na stałym poziomie.

Sprawdzaj tylko odstępstwa od własnej części. Rozdział bez dialogu w części V jest
podejrzany, w części I normalny.

Osobno: czy dialog służy debacie filozoficznej. W pracy 59% u AI wobec 34% u ludzi.
W tej powieści ryzyko jest realne, bo temat sam ciągnie w tę stronę. Test: czy
postacie mówią obok siebie i czegoś chcą, czy wymieniają stanowiska.

### 4. Czas

Najsłabsza oś w całej książce. Chronologia to rosnący licznik: Dzień 0, Dni 1–14,
Dni 15–62, aż do 396. Jedna realna analepsa, rozdział 4 (2033). Złożoność czasowa
jest po stronie ludzkiej w pracy, tutaj jest niska.

Decyzja o przeplocie Ziemia/Mars była trafna i nie została w tej wersji wykonana
do końca. Przy każdym rozdziale pytaj, czy scena musi stać w tym miejscu osi czasu.

### 5. Wybór bohatera

Praca: ludzie piszą wybory moralnie niejednoznaczne, AI daje czyste.

Test na scenę z decyzją: wypisz, co bohater traci przy każdej opcji. Jeśli jedna
kolumna jest pusta, to nie jest wybór, tylko przeszkoda.

### 6. Eskalacja

Nazwij stawkę na początku rozdziału i na końcu jednym zdaniem każdą. Jeśli zdania
są wymienne, rozdział nie podniósł stawki.

## Reguła głosu (nadrzędna wobec osi 1)

Wyprowadzona z dwóch fragmentów zatwierdzonych przez autora: rozdział 4 (Nadia
na stopniu) i rozdział 33–34 (siedem sekund, jednostka rozpoznawcza).

Narratorowi wolno mówić wprost. Nie wolno mu mówić, co to znaczy.

Zdanie przechodzi, jeśli spełnia **co najmniej trzy** z czterech warunków:

| Warunek | Test |
|---|---|
| **Podmiot ze świata** | Podmiotem jest człowiek, struktura, urządzenie, system. Nie „znaczenie", „sens", „wypadkowość", „prawda" |
| **Kotwica** | W tej samej scenie stoi osoba w miejscu, liczba albo przedmiot |
| **Mechanizm zamiast werdyktu** | Zdanie opisuje, jak coś działa, nie jak to ocenić |
| **Konsekwencja** | Zaraz potem ktoś coś robi albo przestaje robić |

Zdanie nie przechodzi, jeśli brakuje trzech z czterech. Wtedy skreśl albo
przepisz tak, żeby podmiotem stała się rzecz, nie pojęcie.

### Wzorce, które działają

Rozdział 4: „Kest nie był potworem. Odpowiadał za marżę, oceniano go z marży,
awansowano z marży." Podmiot to człowiek. Kotwice: cztery minuty, jedenaście lat,
czterysta milionów. Mechanizm, nie wyrok. Konsekwencja: nie wróciła na spotkanie.

Odbieranie sobie łatwej wersji. „Kest nie był potworem", „nikt nie miał złych
intencji", „każdy kawałek był w porządku". Narrator rezygnuje z winnego i przez
to musi opisać strukturę. To jest lemowskie i to zostaje.

Rozdział 33: śmierć schowana w zdaniu technicznym. Fala depolaryzacji, bez
żadnego słowa o emocji. Trzy odmowy z rzędu: nie ma błysku, nie ma dźwięku,
nie ma świadka. Uczucie niesie to, czego brakuje.

Rozdział 34: „Nie istnieje alarm zdolny zgłosić stratę." Podmiot to alarm,
czyli rzecz. Zdanie orzeka o systemie, sprawdzalnie. Dwa zdania i koniec.

Uczciwość fizyczna jako odmowa pocieszenia: „Splątanie nie przyspiesza tej drogi
ani o ułamek sekundy." Reguła świata trzymana wbrew wygodzie sceny. To jest
sandersonowskie i to zostaje.

### Wzorzec, który nie działa

Rozdział 35: „Znaczenie przychodziło po fakcie, nadawane przez tych, którzy
próbowali zrozumieć rezultat." Podmiot to pojęcie. Brak liczby, brak osoby,
brak przedmiotu. Orzeka o znaczeniu, nie o świecie. Po nim nikt niczego nie robi.
Zero z czterech.

Ta sama tonacja co w rozdziale 4, ale bez żadnej kotwicy. Różnica nie leży
w stylu, tylko w tym, do czego zdanie się odnosi.

### Limit sąsiedztwa

Maksimum dwa zdania uogólniające pod rząd, potem powrót do rzeczy. Trzy z rzędu
to alarm niezależnie od tego, czy każde z osobna przechodzi test. W rozdziale 35
są trzy, a obraz czterocentymetrowego aluminium niesie to samo lepiej.

## Format odpowiedzi

Krótko. Tabela sześciu osi ze statusem. Potem najwyżej trzy konkretne rzeczy do
zrobienia, każda z numerem sceny albo cytatem pierwszych czterech słów akapitu.
Bez ogólników w stylu „można pogłębić postać".

Jeśli rozdział jest czysty, powiedz to i skończ. Nie produkuj uwag na siłę.

## Czego nie robić

- Nie zmieniaj kanonu. Nazwy, chronologia i zasady świata są zablokowane.
- Nie proponuj rozbudowy do 80–90 tys. słów. Cel to wersja literacka na ~45 tys.
  bez nowych scen.
- Nie tłumacz wyników na język pracy naukowej. Autor zna badanie.
- Nie chwal, jeśli nie ma za co. Ocena ma być bezpośrednia.

## Dane źródłowe

`references/kalibracja.md` — pełna tabela metryk wszystkich 36 jednostek plus
liczby z pracy StoryScope. Czytaj, gdy potrzebujesz porównać rozdział z konkretnym
innym rozdziałem.
