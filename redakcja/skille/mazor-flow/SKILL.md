---
name: "mazor-flow"
description: 'Drugi przystanek redakcji powieści „Mazor Protocol" Norberta Mazura, po diagnostyce strukturalnej (mazor-redakcja). Przepisuje zamknięty strukturalnie rozdział pod flow czytania i ludzką twarz EVY: skleja posiekane zdania i akapity, odwraca kolejność „fakt, potem reakcja" na „ciało, potem fakt", daje bohaterce chcenie w każdej scenie, bez nazywania emocji i bez nowych faktów. Użyj zawsze, gdy w rozmowie o Mazor Protocol pada „kwadratowo", „flow", „lekkość", „surowo", „sklej zdania", „połącz zdania", „emocje", „ludzka twarz", „utożsamić się", „czyta się ciężko", „czytelnik powiedział", „przystanek 2", „drugie przejście", „przepisz pod czytanie", albo gdy użytkownik wraca do opinii czytelnika strony. Użyj też przy pisaniu nowej sceny z EVĄ. Nie używaj do diagnostyki struktury (to mazor-redakcja) ani do innych tekstów.'
compatibility: python3, bez zewnętrznych bibliotek
---

# Mazor Protocol — przystanek 2: flow i twarz

## Skąd ten przystanek

Czytelnik strony (prolog i rozdz. 1) napisał: tekst kwadratowy, każde zdanie
to osobny twardy fakt, potem konfrontacja z postacią, brak flow, zdania do
połączenia, treść surowa, emocje tylko tam, gdzie są opisane. Pełny cytat
i intencja autora: `references/opinia-czytelnika.md`.

Policzone: w całym maszynopisie 70% akapitów prozy to jedno zdanie, 43% zdań
ma do sześciu słów, czasowniki chcenia i czucia u EVY to 2 na 1000 słów.
Prolog i rozdz. 1 są najbardziej posiekane w książce (55% i 61% zdań do
sześciu słów). Czytelnik ocenił najtwardszy fragment i miał rację co do
całości. Tabela wszystkich rozdziałów: `references/kalibracja-rytmu.md`.

Krótkie zdanie jest podpisem autora i zostaje. Problem to gęstość: krótkie
zdanie działa, gdy stoi po dłuższym oddechu. Gdy wszystko jest krótkie, nic
nie jest krótkie.

## Kolejność z przystankiem 1

Rozdział wchodzi tu dopiero zamknięty w `mazor-redakcja` (wpis w dzienniku
`claude/redakcja-zmiany.md`). Struktura najpierw, proza potem, bo sklejanie
zdań w scenie, która potem wypadnie albo zmieni miejsce, to praca do kosza.

Decyzje przystanku 1 wiążą tu nadal:

- Reguła głosu: narratorowi wolno mówić wprost, nie wolno mówić, co to znaczy.
  Sklejanie nie jest okazją do dopisania sensu.
- Arkusz stylu z dziennika (IHO gąsienicowe, EVA liczy, nie kalkuluje, czas
  teraźniejszy tylko w rozdz. 1 od „Klęka." i w 33–35, bez porównań z życia,
  którego EVA nie pamięta).
- Siedem par refrenów z `claude/mapa-montazu.md` zostaje słowo w słowo.
  Sklejając akapit wokół refrenu, nie ruszaj samego zdania.
- Żadnych nowych faktów, liczb, przedmiotów. Przystanek 2 przestawia i skleja
  to, co jest. Jeśli scena potrzebuje nowej rzeczy, to decyzja autora w osobnej
  rozmowie, nie efekt uboczny przepisywania.

## Procedura

1. Uruchom `scripts/rytm.py rozdział.md --mars` (dla rozdziału ziemskiego bez
   `--mars`). Daje cztery liczby wobec celu.
2. Przeczytaj rozdział tak, jak czyta się na głos: zaznacz miejsca, gdzie
   oddech urywa się po każdym zdaniu, i miejsca, gdzie narrator podaje fakt,
   a EVA reaguje dopiero w następnym akapicie.
3. Dla każdej sceny odpowiedz jednym zdaniem: czego EVA chce teraz, ciałem.
   Jeśli nie umiesz, scena nie ma środka i sklejanie jej nie uratuje.
4. Przepisz scenę trzema operacjami poniżej. Całą scenę, nie fragmenty: autor
   nie rozumie rzeczy wyrwanych z kontekstu, chce widzieć BYŁO i JEST w całości.
5. Uruchom skrypt na nowej wersji. Pokaż liczby przed i po.
6. Zapisz do dziennika jako wpisy `F.<rozdział>.<n>` z BYŁO/JEST całej sceny
   i decyzją autora z datą. Jeden rozdział na sesję.

## Trzy operacje

### 1. Sklej

Dwa akapity, które są jedną percepcją, stają się jednym akapitem. Dwa zdania
„fakt. skutek." stają się jednym przez „bo", „i", „zanim", „dopóki", „aż",
średnik. Książka umie to robić: „Nie płonął, na to było za mało tlenu, ale coś
w środku wciąż się tliło, wypuszczając w górę pasmo brudnego dymu" to jedno
zdanie, które niesie cztery fakty i czyta się jak oddech. Taki ma być domyślny
kształt.

Budżet jednozdaniowych akapitów: zostaje ten, który niesie uderzenie, jakiego
czytelnik ma nie przeoczyć („Zbyt wolno." „Nic więcej." „Klęka."). Reszta idzie
do sąsiada. Test: czy akapit straci coś, gdy stanie się ostatnim zdaniem
poprzedniego. Jeśli nie, skleić.

Nie dodawaj nowych myślników. Autor usunął je z prologu na stronie, bo jego
zdaniem zdradzają pisanie przez AI (15.10.2026, decyzja dla strony; dla
maszynopisu nieprzesądzona, więc przy sklejaniu wybieraj przecinek, „bo",
średnik). Wtrącenie myślnikowe daje dokładnie ten rytm „fakt, dopowiedzenie,
fakt", na który czytelnik się skarży.

### 2. Odwróć: ciało przed faktem

Wzorzec czytelnika „fakt, potem konfrontacja z postacią" wygląda tak: narrator
mówi „Grawitacja niższa", potem „Skąd to wiedziała, nie miała pojęcia". Odwrotna
kolejność: pył opada za wolno, ciało to odnotowuje, dopiero z tego wychodzi
liczba. Prolog robi to dobrze przy chłodzie („Chłód przyszedł pierwszy") i źle
przy kadłubie (narrator opisuje dym, osłonę, odległość, EVA patrzy dopiero potem).

Reguła: w scenie z EVĄ fakt o świecie wchodzi przez jej zmysł albo ruch. Narrator
podaje go gołego tylko wtedy, gdy EVA nie może go wiedzieć (rozdziały ziemskie,
wtręty w rodzaju „W manifeście, którego jeszcze nie znalazła").

### 3. Daj chcenie

W każdej scenie marsjańskiej jedno chcenie, fizyczne, z przeszkodą: chce pić
i nie ma jeszcze wody; chce usłyszeć głos, który nie jest jej; chce wrócić
i ma czterdzieści minut marginesu; chce żyć i wie, co kosztuje pomiar. Chcenie
pada przez ciało i wybór, nie przez nazwę uczucia. „Bała się" wolno napisać raz
na scenę i tylko wtedy, gdy zaraz potem ciało coś robi albo przestaje robić.

Wzorzec do powtarzania jest w rozdz. 2, jedynym, w którym EVA ma wnętrze
powyżej celu: „EVA zaśmiała się, krótko, na wpół szlochem, i sama się tym
zaskoczyła"; „zaczęła odczuwać z tego powodu satysfakcję, której nie umiała
przed sobą uzasadnić". Uczucie, ciało, zdziwienie własną reakcją. To jest głos
tej książki, gdy ma twarz.

Nie rób tego w rozdziałach ziemskich. Ziemia jest kroniką z dystansu i tak ma
zostać; tam tylko operacja 1.

## Łuk twarzy (intencja autora: EVA zmienia się, odkrywając Rhizę w sobie)

Każdy rozdział marsjański ma dołożyć jedną rzecz do twarzy EVY, zgodną z miejscem
w łuku. Sprawdzaj, czy chcenie ze sceny należy do właściwej części.

| Część | Czego EVA chce | Jak to wygląda w ciele |
|---|---|---|
| I (1–6) | oddychać bez bólu, mieć wodę, mieć listę | żebra, kroki, licznik tlenu, rutyna jako pojemnik na strach |
| II (10–15) | usłyszeć głos, który nie jest jej | rozmowy z Siódemką, puste godziny, wyjścia bez celu |
| III (18–23) | żeby IRO nie zgasł; wrócić | cztery minuty tlenu, trzy tygodnie naprawy, „nie chcę tego słuchać sam" |
| IV (26–29) | wiedzieć, czy to ona, czy to w niej | „nie wiem, czy to zdarzyło się światu, czy nam" |
| V (30–34) | żyć, i mimo to zrobić pomiar | drugi rok marsjański, szklarnia, „liczyłam" |

Łuk jest wyprowadzony z maszynopisu, nie dopisany. Zadaniem przystanku jest,
żeby czytelnik go poczuł przed rozdz. 30, a nie wyczytał z rozdz. 30.

## Czego nie ruszać

- Dialogów. Dialog IRO i EVY jest tym, co w książce już ma flow.
- Wpisów do logu (kursywa). To zawór emocji wybrany przez autora. Zamiast
  go zmieniać, dołóż ciało w akapicie przed wpisem, żeby czytelnik wiedział,
  z czego wpis wynika.
- Pierwszych i ostatnich zdań scen, jeśli są jednozdaniowe. To są progi.
- Niczego w rozdziałach 33–35 poza sklejaniem: tam posiekanie jest formą
  (trzy odmowy, siedem sekund, jednostka bez pytań).

## Przykład jednej operacji (prolog, scena 1, po przystanku 1)

BYŁO, siedem akapitów:

> Potem niebo.
>
> Koloru rdzy, za duże, za płaskie. Nie miała z czym go porównać, a mimo to wiedziała, że jest nie takie, jakie powinno być. Skądś. Nie z pamięci — pamięci nie było — tylko z czegoś głębiej, z jakiegoś osadu w ciele, który najwyraźniej pamiętał więcej niż ona sama.
>
> Usiadła, bo ciało kazało jej usiąść, zanim umysł zdążył zapytać dlaczego.
>
> Siedziała w pyle, o krok od kapsuły ratunkowej. Właz był otwarty. Nie pamiętała, żeby z niej wychodziła.
>
> Kombinezon trzeszczał przy każdym ruchu, sztywny od zimna, pokryty warstwą drobnego pyłu, który przy najlżejszym drgnieniu unosił się i opadał z nieprzyzwoitą powolnością.
>
> Zbyt wolno.
>
> Coś w niej odnotowało również to.

JEST, trzy akapity, bez nowych faktów. „Zbyt wolno." zostaje krótkie i osobno,
bo niesie moment, w którym ciało zauważa grawitację; dostaje tylko sąsiada:

> Potem niebo, koloru rdzy, za duże i za płaskie. Nie miała z czym go porównać, a mimo to wiedziała, że jest nie takie, jakie powinno być; nie z pamięci, bo pamięci nie było, tylko z jakiegoś osadu w ciele, który najwyraźniej pamiętał więcej niż ona sama.
>
> Usiadła, bo ciało kazało jej usiąść, zanim umysł zdążył zapytać dlaczego, i dopiero wtedy zobaczyła, że siedzi w pyle o krok od kapsuły ratunkowej, z włazem otwartym, choć nie pamiętała, żeby z niej wychodziła. Kombinezon trzeszczał przy każdym ruchu, sztywny od zimna, a pył, którym był pokryty, unosił się przy najlżejszym drgnieniu i opadał z nieprzyzwoitą powolnością.
>
> Zbyt wolno. Coś w niej odnotowało również to.

Pokazuj autorowi zawsze w tej formie: cała scena BYŁO, cała scena JEST, liczby
ze skryptu przed i po, jedno zdanie, co zostało jednozdaniowe i dlaczego.

## Format odpowiedzi

Krótko. Tabela czterech liczb przed i po. Potem scena po scenie: BYŁO, JEST,
jedno zdanie o chceniu EVY w tej scenie. Bez pochwał, bez ogólników. Jeśli
scena nie potrzebuje przejścia (liczby w celu, chcenie czytelne), powiedz to
i idź dalej.

Na końcu rozdziału: NIESPRAWDZONE (jedno założenie) i TEST (najtańsze
sprawdzenie poza czatem). Pierwszy test tego przystanku jest ustalony: ten sam
czytelnik, przepisany prolog i rozdz. 1, jedno pytanie: czy chciałeś czytać
dalej.
