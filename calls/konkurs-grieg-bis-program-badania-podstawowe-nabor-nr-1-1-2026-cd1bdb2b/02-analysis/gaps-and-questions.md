# Ograniczenia, rozbieżności i założenia

## Wynik kontroli technicznej z 21 listopada 2026 r.

W analizie wykorzystano wszystkie 39 zarejestrowanych dokumentów. Generator przeszedł kontrolę struktury, źródeł, dodawania grup, profilu oceny i eksportu pustego wzoru. Na kopii z testowymi rekordami sprawdzono wybór wielu partnerów, mapowanie panelu NCN na dziedzinę oraz odrębne sumowanie kosztów dwóch podmiotów i podwykonawstwa.

Dalsza weryfikacja budżetu dotyczy tych pól tylko do odczytu. Ich formuły wymagają potwierdzenia w OSF.

`Q-342`, `Q-505`, `Q-506`, `Q-507`, `Q-508`, `Q-509`, `Q-510`, `Q-511`, `Q-512`, `Q-513`, `Q-514`, `Q-525`, `Q-526`, `Q-527`, `Q-528`, `Q-529`, `Q-530`, `Q-531`, `Q-532`, `Q-533`, `Q-577`, `Q-578`.

Po automatycznej naprawie uzupełniono operacje 52 pól. Przy lokalnej korekcie ustalono 10 kolejnych operacji, obejmujących mapowanie dziedziny i sumy kosztów według podmiotu oraz kategorii. Zależności korzystają z wartości podmiotu wskazanego w Q-499. Pozostałe 22 pozycje mają jawny status braku potwierdzonej formuły. Budżet nie jest kompletny do złożenia.

## Ustalenia i ograniczenia z etapu automatycznej analizy

Poniższy zapis zachowuje informacje z poprzedniej próby, w tym wskazane wtedy ograniczenia techniczne. Bieżący wynik kontroli przedstawiono wyżej.

## Stan kontynuacji

Zachowano zgodę z 2026-11-19T16:56:37.830854+00:00 i wcześniejsze ustalenia. Data odniesienia: 21 listopada 2026 r., Europe/Warsaw; dokładnej godziny rozpoczęcia nie dostarczono.

Właściwy formularz, oba Guide oraz pozostałe materiały są w paczce. Pięć DOC pomocy ma ID, SHA-256 i odczyty: SRC-c16cabe58db4, SRC-143ad482e11e, SRC-b93bead2f52c, SRC-f52b87768af9, SRC-4c88a09e7e9b. Historyczne błędy czytnika nie oznaczają aktualnego braku tych tekstów. Nie ponawia się ich wyszukiwania.

Wykorzystano dodatkową notatkę SRC-9ecf13e31768:part-0001 dotyczącą s. 10–13 i kontrolnego odniesienia do s. 4, SHA-256 f98e77b771e456293d293f9653c76093ef98c037f616c8feccc20fcea1d311bd. Nie jest to odczyt obrazów stron. Potwierdzono siedem kolumn personelu, dziesięć pól aparatury, cztery kolumny innych bezpośrednich, trzy pośrednich i cztery podsumowań. W źródle nie odnaleziono dodatkowych wejść lub równań rozstrzygających wskazane alokacje, wkłady i kwotę grantu. Nie żąda się ponownie tego samego fragmentu.

Kontrola aplikacji z 2026-11-21T15:41:11.646880+00:00 zgłaszała 84 pola wyliczane bez odpowiedz.operacja. Poprzedniego błędu Q-001 w niej nie zgłoszono. W nowej definicji uzupełniono operacje 52 istniejących pól: Q-283, Q-328, Q-346, Q-500–Q-504, Q-519, Q-524, Q-535–Q-575 i Q-579. Dodano wyliczany Q-580 jako techniczny mianownik przeliczenia EUR. Nie wykonano ponownej kontroli; nie deklaruje się usunięcia całego błędu.

Pozostałe 32 pozycje: Q-007, Q-342, Q-505–Q-518, Q-520–Q-523, Q-525–Q-534, Q-577 i Q-578. Zachowują pochodzenie wyliczane i nie mają zastępczych operacji. Definicja nadal nie spełnia wymogu kompletu operacji generatora.

## Ustalenia techniczne

Przekazany kod obsługuje rok, dodatnie, roznica, procent, pomnoz, kolejnosc, wybierz_z_grupy, pole, polacz, dodaj, kategoria, z_powiazania, suma i podsumowanie. Nie wykonuje treści reguly; nie ma operacji mapowania panelu na domenę ani jawnego trybu nieustalonej formuły. Brak zależności i cykle są błędami struktury, których nie wolno ukrywać pustym wynikiem.

ID grup pochodzi z ID bloku. Poprawiono grupa_powiazana z E/O na podmioty/osoby, bez zmiany Q-ID, prefiksów lub rzeczywistych danych. suma porównuje pole_filtra z literalnym wartosc_filtra albo ID bieżącej instancji. W B-01 nie można w ten sposób porównać kosztu z wartością E-01 wybraną w Q-499; literalne Q-499 również jej nie zastępuje. Poprawne agregowanie wymaga rozłożenia zależności lub obsługi wartości filtra pobieranej z pola, z zachowaniem jednej podstawy kosztu.

Operacje pieniężne silnika zwracają dwa miejsca dziesiętne. Q-580 = 100 × Q-576 daje dokładnie 424,26. Operacja procent(kwota PLN, Q-580) jest arytmetycznie równa kwota PLN / 4,2426 i zaokrągla wynik tylko na końcu. Unika przybliżonej odwrotności i podwójnego zaokrąglenia. Jest to organizacja techniczna obliczenia, nie oficjalne pytanie lub potwierdzona reguła zaokrąglania NCN.

Parser powiązań sprawdza cały wielowierszowy wybór jako jedno ID. Może błędnie zgłaszać brak powiązanej pozycji przy kilku poprawnych ID Q-052/Q-081. Nie usunięto wielokrotności w celu obejścia tego ograniczenia.

## Założenia robocze

| ID | Podstawa i decyzja | Skutek |
| --- | --- | --- |
| ASS-001 | Niepodany limit nie oznacza zera lub nieograniczoności | Bez wymyślonych limitów |
| ASS-002 | Niepotwierdzony słownik rozpoznanego pytania pozostaje wyborem z pustymi opcjami | Ręczny kod/nazwa i dopasowanie w OSF |
| ASS-003 | POL-on/REGON dopuszczają ręczny wpis przy braku rekordu | Dane podmiotów nie są w całości osf |
| ASS-004 | Role E, właściciele dorobku i wybór podmiotu podsumowania są technicznymi relacjami | Nie są dodatkowymi wymaganiami NCN; ID grup odrębne od prefiksów |
| ASS-005 | Entities zadania nie określa krotności | Zachowano techniczne dopuszczenie kilku E, bez potwierdzenia kontrolki OSF |
| ASS-006 | Roczna i łączna kwota personelu oraz wkłady aparatury to odrębne rozpoznane wejścia | Nie zgadywać czasu, FTE, amortyzacji lub sumy wkładów |
| ASS-007 | Źródło pokazuje 3 kolumny pośrednich i 4 innych tabel | Bez kalendarza, czwartego wejścia lub automatycznego zera |
| ASS-008 | Obliczenia mają prawidłowe zależności albo pozostają nierozstrzygnięte | Nie zastępować zerem, pustą stałą, niepowiązanym polem lub osf |
| ASS-009 | Opis i popularnonaukowe mają jedno miejsce redakcji | PDF jest artefaktem wynikowym |
| ASS-010 | Oficjalne DOC/XLSX zachowują układ | Uploady i specyfikacje nie tworzą drugiej bazy odpowiedzi |
| ASS-011 | Powtórzona nazwa przedsiębiorcy oznacza ten sam podmiot | Daty i miejscowości o różnych znaczeniach pozostają odrębne |
| ASS-012 | DOC współpracy zawiera cztery stałe alternatywy | Minimum jeden TAK/YES, można kilka; bez NO/NIE i domyślnych wyborów |
| ASS-013 | PL/EN wymagają zgodności znaczenia | Bez walidacji identyczności znaków tłumaczeń |
| ASS-014 | Kurs wniosku jest odrębny od historii pomocy, EDB i dyskonta | Nie podstawiać go automatycznie do XLSX |
| ASS-015 | Q-580 jest wyłącznie wyliczanym pomocniczym mianownikiem | Nie wymaga odpowiedzi i nie dodaje oficjalnego pytania |

## Rejestr kwestii

| ID | Źródła i lokalizacja | Wpływ i postępowanie |
| --- | --- | --- |
| GAP-001 | Formularz s. 12–13, personnel costs and scholarships, including | Dodatkowy odczyt nadal nie ujawnia nazw podwierszy. Nie rekonstruować z ról; pokrycie wyliczanej podhierarchii niepotwierdzone |
| GAP-002 | Formularz s. 10–13; FAQ 2027–2029/2030 | Źródło nie podaje rozkładu personelu/aparatury ani mapowania 3→4. Odczyt wykonany przez backend nie rozstrzygnął formuł; nie ponawiać tego samego żądania |
| GAP-003 | Guide s. 12/FAQ pełny etat, formularz s. 14 część i emerytura | Zachować rozbieżność zatrudnienia PI |
| GAP-004 | FAQ administracja część etatu/0,75 wobec 1 FTE dzielonego na maks. 2 | Bez twardej walidacji minimum FTE; obowiązek stanowiska i maksimum osób zachowane |
| GAP-005 | Ogłoszenie s. 3, Guide s. 12, umowa Annex II 5.1, formularz s. 12–13 i FAQ | Około/normalnie 40% wobec maksimum; bez wymyślonej tolerancji, limit łączny donorów |
| GAP-006 | FAQ 31.12.2030, Guide s. 13, Regulacje art. 8.2/8.14 | Rozdzielić projekt, umowę, 30.04.2031 i płatność ostatniej faktury; bez założenia kwalifikowalnego maja 2031 |
| GAP-007 | Formularz s. 12 NO SCO→25%, Guide s. 18, State aid, rozporządzenie 2025 §12 ust. 2 | Relacja do pomocy do 20% i wejście stawki innych podmiotów nieustalone; nie sumować reżimów lub baz |
| GAP-008 | Guide/FAQ lipcowe 3500 rekomendowane, wrześniowe minimum | Nie ustanowiono twardego minimum; rozdzielić NCN 1000–5000 i doktoranckie |
| GAP-009 | FAQ post-doc i early-stage podczas zadania | Nie utożsamiać 12-letniego okna post-doc ze statusem 7-letnim; przerwy i granica dnia nieustalone |
| GAP-010 | Guide s. 28 i historyczny raport płci | Brak wiążącego progu/listy premii; raport nie zastępuje decyzji operatora |
| GAP-011 | Formularz s. 10 pkt 5, webinar s. 30 | Brak maksimum/okresu wobec 5 projektów i 10 lat; brak twardego limitu warsztatu nie potwierdza nieograniczoności |
| GAP-012 | Guide s. 9–12, Lead LI | Kraj dopuszczony, szczegółowa ścieżka zatwierdzenia nieustalona |
| GAP-013 | Formularz s. 5 pkt 9, Guide s. 35, Regulacje art. 3.4 | Minimum działania bez progu wobec progu >1 mln; zachować opis i odrębne obowiązki realizacyjne |
| GAP-014 | Guide s. 18/35, partnerstwo art. 8.4.5 | Natychmiastowy OA wobec 6/12 miesięcy embarga; ogólny wzór nie potwierdza odstępstwa |
| GAP-015 | Guide i odniesienia roczne partnerstwa/formularza/etyki | Harmonogram raportów i przekazania zgód wymaga umowy, bez nowych pól aplikacyjnych |
| GAP-016 | Guide s. 33–34, PA03 | Nierozstrzygnięte dokładnie 430 000 EUR i podstawy; osobno polski audyt projektu ≥2 mln PLN |
| GAP-017 | Formularz s. 14–15 i procedura s. 7 | Właściwy rodzaj podpisu według dokumentu; pomoc kwalifikowany PAdES; approved nie dowodzi certyfikatu lub umocowania |
| GAP-018 | Formularz s. 14 pkt 10–11 i Guide | Urwany pkt 10, data ustawy 2019 wobec 2012; bez rekonstrukcji oficjalnej deklaracji |
| GAP-019 | Partnerstwo accession/zasoby rzeczowe i Guide | Wzór nie znosi zakazu nowych partnerów i wkładu rzeczowego |
| GAP-020 | Partnerstwo Attachment 5 | Spłaszczone scalenia/sumy i przypisy * ** niepotwierdzone; bez wymyślonych komórek |
| GAP-021 | DMP i kodeks rzetelności | 10 lat rozsądne bez początku i minimum 5 od publikacji z dłuższymi wymogami; bez jednej daty usunięcia |
| GAP-022 | Pięć DOC pomocy | Brak tekstów domknięty; pozostałe ograniczenia graficzne i językowe nie uzasadniają ponawiania wyszukiwania |
| GAP-023 | Formularz i konkretna wersja OSF | Słowniki, krotność Entities i wspólna/per-podmiot odpowiedź podobnych badań niepotwierdzone; jawne relacje techniczne |
| GAP-024 | XLSX metryka i historyczne podstawy | Wersja publikacyjna/prawna niepotwierdzona; zachować oryginał |
| GAP-025 | XLSX EN C118 i PL C116 | Malejące wobec rosnących odsetek; bez milczącego scalania lub poprawiania |
| GAP-026 | XLSX E.5 i E.8 | Obrót tabeli, waluta, kontynuacja i krotność nieustalone; 10 miejsc nie wyznacza maksimum |
| GAP-027 | XLSX | Formuły, walidacje, ochrona, scalenia i trzeci arkusz nie sprawdzone; brak tekstu nie oznacza pustego arkusza |
| GAP-028 | XLSX A.1/A.9/E.6/E.7/G | NIP/inny numer, to be provided, a.1.10 i różnice notatek C2; niepewnego słownika nie publikować jako zweryfikowanego |
| GAP-029 | Metadane pytań i ogłoszenie | Nie potwierdzono 29.09 wobec 7 dni roboczych przed zamknięciem |
| GAP-030 | PL ogłoszenie s. 10 i EN | Etykieta otwarcia 30.09 błędna względem pozostałych lokalizacji; zachowano zamknięcie i pierwszeństwo EN ogłoszenia |
| GAP-031 | Dokumenty płatności | Poprzednia/wszystkie płatności i transfer 15/30 dni pozostają rozróżnione |
| GAP-032 | Dokumenty odwołań | 14 roboczych/14 dni i różne etapy nie są ujednolicone |
| GAP-033 | DOC VAT PL/EN | Zwiększenie odzyskiwalności wobec szerszych zmian wpływających na zakres; bez ogólnego pierwszeństwa języka |
| GAP-034 | DOC amortyzacji | Art. 12 pkt 2/Article 12 (2) i nieciągłe EN nie ustanawiają formuły ani powiązania z ryczałtem §12 ust. 2 |
| GAP-035 | DOC współpracy | Widely/infrastructures i wtórna Tabela 2 b/c; pełny tekst zawiera a–d, nie usuwać a/d lub dodawać NO |
| GAP-036 | DOC współpracy, tytuł i alternatywy | Nie ustanawiać dodatkowego zakazu wkładu ponad udokumentowane warunki; IP i rynek wymagają weryfikacji |
| GAP-037 | Rejestr i metadane pobrania | 39 wobec 34 dokumentów, wcześniejszy fingerprint; aplikacja powinna uzgodnić, nie wymyślono nowego skrótu |
| GAP-038 | Generator i parser, aktualna kontrola | Uzupełniono zapisy operacji 52 istniejących pól; 32 nadal nierozstrzygnięte. Brak obsługi nieustalonego obliczenia nie uprawnia do pozornej formuły |
| GAP-039 | Parser suma i powiązania | Poprawiono ID grup; dynamiczne filtrowanie kart B po wartości Q-499 nadal wymaga prawidłowego grafu zależności |
| GAP-040 | Parser money/procent/pomnoz | Dwa miejsca są zachowaniem silnika. Q-580 pozwala uniknąć podwójnego zaokrąglenia EUR; zgodności z OSF nie potwierdzono |
| GAP-041 | Parser check_value | Kilka powiązanych ID może zostać ocenione jako jeden ciąg; nie zmieniono semantyki wielokrotnych wyborów |
| GAP-042 | Dodatkowy odczyt formularza s. 4,10–13 | Nie ustalono, czy podsumowania obejmują pełne kwalifikowalne lub grantowe koszty. Osobne wkłady są jawne przy aparaturze i pomocy, nie ma potwierdzonego dodatkowego wejścia grantu. Q-577/Q-578 nie mogą być utożsamione z Total costs lub zerem |

Otwarcie według ogłoszenia 17.06.2026 o 14:00 CEST, uruchomienie OSF 24.06 bez godziny i zapowiedź dostępności nie później niż 25.06 są różnymi zdarzeniami, odrębnymi od publikacji PDF. Nie wykonano świeżej kontroli stron lub prawa.

Nie zidentyfikowano braku całego głównego wzoru lub sprzeczności uniemożliwiającej wyznaczenie rozpoznanych miejsc odpowiedzi. Nierozwiązane zależności i możliwości silnika są ograniczeniami technicznymi; nie należy na tej podstawie potwierdzać gotowości wzoru. Nie wykonano generatora, testów, eksportu, oględzin ani publikacji. Profil oceny pozostaje w wersji 3; rozpoczętych wniosków nie aktualizuje się automatycznie.