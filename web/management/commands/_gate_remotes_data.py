"""Dane i treści dla komendy create_gate_remotes (kategoria „Piloty do bram”).

Treści są neutralne: nie piszemy, że pilot jest zamiennikiem ani że jest
oryginalny – właściciel nie ma co do tego pewności. Producenta napędu, do którego
pilot pasuje, trzyma pole compatible_brand (na stronie: „Do napędów: …”).
Pole brand jest puste, dopóki oryginalność nie zostanie potwierdzona
(ustaw "brand_is_manufacturer": True w danym pilocie, aby markę ustawić na producenta).

Fakty techniczne (częstotliwość, typ kodu) pochodzą ze źródeł w SOURCES.
Procedur programowania nie podajemy – w FAQ jest bezpieczna odpowiedź ogólna.

{price} w tekstach jest podstawiane aktualną ceną produktu przy każdym
uruchomieniu komendy (cena 69 zł jest tymczasowa).
"""

import os

SERVICE_URL = "/uslugi/mobilne-kodowanie-pilotow-do-bram"
PHONE = "506 029 980"
ADDRESS = "ul. Wspólna 2 w Rybnej"
HOURS = "po wcześniejszym umówieniu"  # brak stałych godzin otwarcia
DEFAULT_PRICE = "69.00"
DEFAULT_QTY = 1
GOOGLE_PRODUCT_CATEGORY = "6741"  # Dom i ogród > Sprzęt AGD > Piloty i klawiatury do bram garażowych

SAFE_ANSWER = (
    "Procedura zależy od modelu odbiornika. Najprościej sprawdzić ją w instrukcji "
    f"napędu albo zadzwonić: {PHONE}, pomogę ustalić model i zaprogramuję pilota."
)

LINK_CLASS = "text-blue-600 underline"


def link(anchor, href=SERVICE_URL):
    return f'<a class="{LINK_CLASS}" href="{href}">{anchor}</a>'


# --- Producenci ------------------------------------------------------------------
# slug -> dane; "aliases" to nazwy istniejących rekordów Brand do dopasowania.
BRANDS = {
    "nice": {
        "name": "Nice",
        "aliases": ["Nice"],
        "description": "Włoski producent automatyki do bram wjazdowych, bram garażowych, szlabanów i rolet.",
        "website": "https://www.niceforyou.com",
    },
    "came": {
        "name": "CAME",
        "aliases": ["CAME", "Came"],
        "description": "Włoski producent automatyki do bram przesuwnych, skrzydłowych i garażowych oraz szlabanów.",
        "website": "https://www.came.com",
    },
    "faac": {
        "name": "FAAC",
        "aliases": ["FAAC", "Faac"],
        "description": "Włoski producent napędów do bram wjazdowych i garażowych oraz szlabanów.",
        "website": "https://www.faac.com",
    },
    "bft": {
        "name": "BFT",
        "aliases": ["BFT", "Bft"],
        "description": "Włoski producent automatyki do bram, drzwi garażowych i szlabanów.",
        "website": "https://www.bft-automation.com",
    },
    "beninca": {
        "name": "Beninca",
        "aliases": ["Beninca", "Benincà"],
        "description": "Włoski producent napędów do bram przesuwnych, skrzydłowych i garażowych.",
        "website": "https://www.beninca.com",
    },
    "somfy": {
        "name": "Somfy",
        "aliases": ["Somfy", "SOMFY"],
        "description": "Francuski producent napędów do bram, rolet, markiz i żaluzji.",
        "website": "https://www.somfy.pl",
    },
    "hormann": {
        "name": "Hörmann",
        "aliases": ["Hörmann", "Hormann"],
        "description": "Niemiecki producent bram garażowych, drzwi i napędów do bram.",
        "website": "https://www.hormann.pl",
    },
    "wisniowski": {
        "name": "Wiśniowski",
        "aliases": ["Wiśniowski", "Wisniowski", "WIŚNIOWSKI"],
        "description": "Polski producent bram garażowych i wjazdowych, ogrodzeń, drzwi oraz napędów do bram.",
        "website": "https://www.wisniowski.pl",
    },
    "elmes": {
        "name": "Elmes",
        "aliases": ["Elmes", "ELMES", "Elmes Elektronik"],
        "description": "Polski producent radiowych systemów zdalnego sterowania i bezprzewodowych systemów alarmowych.",
        "website": "https://www.elmes.pl",
    },
}

# --- Kategoria -------------------------------------------------------------------
CATEGORY = {
    "name": "Piloty do bram",
    "slug": "piloty-do-bram",
    "parent_slug": "produkty",
    "order": 3,
    "item_label": "Piloty do bram",
    "h1_tag": "Piloty do bram garażowych i wjazdowych",
    "meta_title": "Piloty do bram Nice, CAME, FAAC, Hörmann – {price} zł | Rybna",
    "meta_description": (
        "Piloty do bram od {price} zł: Nice, CAME, FAAC, BFT, Beninca, Somfy, "
        "Hörmann, Wiśniowski, Elmes. Wysyłka, kodowanie w Rybnej lub z dojazdem."
    ),
    "description": (
        "Piloty do bram wjazdowych i garażowych z napędami Nice, CAME, FAAC, BFT, "
        "Beninca, Somfy, Hörmann i Wiśniowski oraz do systemów Elmes. Pilot od "
        "{price} zł, z wysyłką albo do odbioru w Rybnej."
    ),
    "seo_text": (
        '<h2 class="mt-6 mb-2 text-xl font-semibold">Jak dobrać pilot do bramy</h2>'
        "<p>Zanim zamówisz pilota, ustal, do jakiego systemu ma pasować. Najszybciej "
        "zrobisz to na trzy sposoby. Po pierwsze, obejrzyj obecny pilot – producent "
        "zwykle umieszcza logo i nazwę modelu na obudowie albo na tylnej ściance pod "
        "klapką baterii. Po drugie, znajdź naklejkę znamionową na napędzie bramy lub na "
        "obudowie centrali sterującej – jest na niej marka i model napędu. Po trzecie, "
        "sprawdź częstotliwość: większość systemów pracuje na 433,92 MHz albo na 868 MHz "
        "i pilot z innego pasma nie zadziała, nawet jeśli wygląda podobnie.</p>"
        "<p>Pilot musi pasować do odbiornika, a nie tylko do marki napędu. Ten sam "
        "producent stosuje różne systemy radiowe, z kodem stałym albo zmiennym, więc "
        "dwa piloty jednej marki nie zawsze są zamienne. Przy każdym pilocie opisuję, "
        "do jakiego systemu jest przeznaczony i jak to sprawdzić u siebie.</p>"
        "<p>Nowy pilot trzeba zapisać w pamięci odbiornika. Możesz to zrobić "
        f"samodzielnie według instrukcji napędu albo przyjechać do punktu przy {ADDRESS} "
        f"({HOURS}). Jeśli nie masz czasu albo nie wiesz, gdzie jest sterownik, zamów "
        f"{link('pilot do bramy z dojazdem i programowaniem')}. Gdy masz wątpliwości, "
        f"czy pilot będzie pasował, zadzwoń: {PHONE} – pomogę ustalić model, zanim "
        "złożysz zamówienie.</p>"
    ),
}

# --- Źródła faktów (raport dla właściciela, nie publikowane) ---------------------
SOURCES = {
    "faac_xt4": [
        "https://www.manualslib.com/manual/2118061/Faac-Xt-868-Slh-Lr.html (deklaracja FAAC: 868,35 MHz)",
        "https://manuals.plus/m/0ccc1b44192aae7b508b6aa8ebd52429c1bbd98a15caedb52729aeb1cae4d5a3 (instrukcja XT2/XT4 868 SLH LR)",
    ],
    "hormann_bisecur": [
        "https://www.vartai.eu/uploads/userfiles/pdf/Pulteliai/Hormann/HORMANN%20hse%204%20bs/hoermann-hse4-bisecur-DE.pdf (instrukcja Hörmann TR20A229)",
        "https://garagentore-weber.de/hoermann-hse-4-bs/",
    ],
    "beninca_togo": [
        "https://www.beninca.com/en/product/transmitters/to-go2va.html",
        "https://benincauk.co.uk/p/to-go-va/ (2VA zastępuje wycofany 2WV; odbiorniki ONE2WB, ONE2WI)",
    ],
    "came_top432na": [
        "https://ivolta.pl/top-432na-pilot-dwukanalowy/2547/produkt/",
        "https://twojabrama.pl/promocje/3206-promocja-came-pilot-dwukanalowy-top-432na-top-432-sa.html",
        "https://all4gates.eu/handsender-came-top-432na.html",
    ],
    "nice_flor": [
        "https://napeddobramy.pl/pilot-4-kanalowy-nice-flo4r-s",
        "https://sklep-elektronik.pl/automatyka-dla-domu/pilot-do-bram-nice-flor-s-4-kanalowy-43392mhz-oryginal-flo4r-s.html",
    ],
    "nice_smilo": [
        "https://www.liberotech.it/ww/433-92-mhz-4ch-rolling-code-radio-controlled-nice-smilo-sm4.html",
        "https://www.zenderservice.be/en/products/nice-smilo-sm4-afstandsbediening",
    ],
    "bft_mitto": [
        "https://automatyka.shop/product-pol-31-PILOT-DO-BRAM-BFT-MITTO-B2-RCB-2-KANALOWY.html",
        "https://sklep-elektronik.pl/automatyka-dla-domu/pilot-do-bram-bft-mitto-b2-rcb-b-rcb02-2-kanalowy.html",
    ],
    "wisniowski_4k": [
        "opis hurtowni (2026-12): 433,92 MHz, rolling code, 4 kanały, CR2032, ST1/ST2/Optimum/Cover/Pulsar/4k433, bez MIDO, wybrane Lunar/U-Move/GO, odbiorniki Eldrim np. eL3V5Q",
        "https://www.remote-control-world.eu/gates-doors-c-696/p-remote-control-radiorf-for-wisniowski-st1-st2-optimumcover-pulsar-43392-mhz-same-design-and-functions-p-p-90994 (433,92 MHz, kod zmienny, CR2032)",
    ],
    "elmes_dwb100ht": [
        "opis hurtowni (2026-12): KEELOQ, 433,92 MHz, 3–5 mW, ok. 100 m, GP23A 12 V w komplecie, 50×37×14 mm, tylko urządzenia Elmes",
        "https://www.pluscom.pl/en/elmes-dwb100ht-two-channels-transmitter-p3115.html",
        "https://esal.pl/system-elmes/185-dwb100ht-pilot-dwukanalowy-elmes.html (czerwony i zielony przycisk)",
    ],
}

GENERAL = "odpowiedź ogólna (brak potwierdzonej instrukcji dla tego egzemplarza)"

# --- Piloty ----------------------------------------------------------------------
# Klucze:
#   service_id     – pozycja usługowa, z której kopiujemy plik zdjęcia (nowy plik)
#   image_file     – zamiast service_id: plik z IMAGES_DIR (zdjęcie od właściciela)
#   compatible     – slug producenta napędu (BRANDS)
#   label          – „{Producent} {Model}” używane w frazach i FAQ
#   meta_label     – wersja do meta title
#   specs          – lista (parametr, wartość); tylko potwierdzone dane
#   battery        – typ baterii; None = niepotwierdzony (FAQ o baterii pominięte)
#   sources        – klucz SOURCES albo None
#   brand_is_manufacturer – True dopiero po potwierdzeniu oryginalności
REMOTES = [
    {
        "service_id": 656,
        "compatible": "bft",
        "label": "BFT Mitto",
        "meta_label": "BFT Mitto 433,92 MHz",
        "name": "Pilot do bramy BFT Mitto – 433,92 MHz",
        "slug": "pilot-bft-mitto",
        "sku": "PB-BFT-MITTO-007",
        "color": "czarny",
        "specs": [
            ("Do napędów", "BFT (system Mitto)"),
            ("Częstotliwość", "433,92 MHz"),
            ("Typ kodu", "zmienny (rolling code)"),
            ("Liczba przycisków", "2"),
            ("Kolor", "czarny"),
        ],
        "battery": None,
        "sources": "bft_mitto",
        "short": "Pilot BFT Mitto: 2 przyciski, 433,92 MHz, kod zmienny. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot do bramy BFT Mitto 433,92 MHz z kodem zmiennym za {price} zł. Sprawdź zgodność z napędem BFT i jak dodać pilota. Wysyłka lub kodowanie w Rybnej.",
        "intro": (
            "Pilot BFT Mitto to dwuprzyciskowy nadajnik do bram wjazdowych i garażowych "
            "z automatyką BFT. Piloty z rodziny Mitto pracują na częstotliwości 433,92 MHz "
            "z kodem zmiennym, czyli przy każdym naciśnięciu przycisku wysyłają inny "
            "sygnał. Taki pilot przyda się jako dodatkowy egzemplarz dla domownika, "
            "zapasowy pilot do drugiego samochodu albo następca pilota, który zgubił się "
            "lub uległ zniszczeniu. Dwa przyciski pozwalają obsłużyć np. bramę wjazdową "
            "i garażową, jeśli Twoja instalacja ma dwa kanały."
        ),
        "compat": (
            "Pilot jest przeznaczony do instalacji, w których działają piloty BFT Mitto – "
            "w starszej wersji Mitto 2 i w nowszej Mitto B2, które według sprzedawców są "
            "ze sobą zgodne. Odbiornik radiowy może być wbudowany w centralę sterującą "
            "napędu albo zamontowany osobno. Sam napis BFT na napędzie nie przesądza "
            "o zgodności, bo liczy się odbiornik. Jeśli nie wiesz, jaki masz, wyślij mi "
            "zdjęcie naklejki z napędu lub obecnego pilota – sprawdzę to przed zakupem."
        ),
        "recognize": (
            "Pilot BFT Mitto ma płaską, prostokątną obudowę z zaokrąglonymi rogami, "
            "dwa przyciski obok siebie w górnej części i logo BFT w dolnej. Model i "
            "częstotliwość znajdziesz zwykle na tylnej ściance pilota lub pod klapką baterii. "
            "Drugą wskazówką jest naklejka znamionowa na napędzie albo na skrzynce centrali – "
            "jeśli jest na niej BFT i oznaczenie 433 MHz, to dobry trop."
        ),
        "prog_intro": "Pilot BFT Mitto trzeba zapisać w pamięci odbiornika Twojej bramy.",
        "replace_answer": (
            "Tak, jeśli obecny pilot to BFT Mitto (Mitto 2 lub Mitto B2) i brama działa "
            "w systemie 433,92 MHz z kodem zmiennym. Nie zastąpi pilotów innych marek "
            "ani systemów. W razie wątpliwości wyślij zdjęcie starego pilota lub "
            f"zadzwoń: {PHONE}."
        ),
    },
    {
        "service_id": 659,
        "compatible": "beninca",
        "label": "Beninca To.Go",
        "meta_label": "Beninca To.Go 2-kanałowy",
        "name": "Pilot do bramy Beninca To.Go 2-kanałowy",
        "slug": "pilot-beninca-togo",
        "sku": "PB-BENINCA-TOGO-005",
        "color": "czarny z szarymi przyciskami",
        "specs": [
            ("Do napędów", "Beninca (seria To.Go)"),
            ("Liczba przycisków", "2"),
            ("Kolor", "czarny, szare przyciski"),
        ],
        "battery": None,
        "sources": "beninca_togo",
        "short": "Pilot Beninca To.Go z dwoma szarymi przyciskami. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot Beninca To.Go z 2 przyciskami za {price} zł. Sprawdź, którą wersję To.Go masz i jak dodać pilota do bramy. Wysyłka, odbiór lub kodowanie w Rybnej.",
        "intro": (
            "Pilot Beninca To.Go ma czarną obudowę z dwoma szarymi przyciskami i napisem "
            "TO.GO w dolnej części. Jest przeznaczony do bram wjazdowych i garażowych "
            "z napędami Beninca, w których pracują piloty z serii To.Go. Dwa kanały "
            "pozwalają sterować np. bramą wjazdową i furtką albo dwiema bramami, jeśli "
            "odbiornik to obsługuje. Zanim zamówisz, ustal, którą wersję To.Go masz "
            "w domu – w tej serii są modele o różnym kodowaniu, a od tego zależy, czy "
            "odbiornik przyjmie nowego pilota."
        ),
        "compat": (
            "Beninca produkowała piloty To.Go w kilku wersjach. Obecny model TO.GO 2VA "
            "zastąpił wycofany TO.GO 2WV, a oba różnią się sposobem kodowania. Dlatego "
            "zgodność tego pilota zależy od odbiornika zamontowanego w Twojej instalacji, "
            "a nie od samej marki napędu. Jeśli masz stary pilot, porównaj oznaczenie na "
            "jego tylnej ściance. Gdy nie masz pewności, wyślij mi zdjęcie pilota albo "
            "naklejki z napędu – pomogę ustalić wersję przed zakupem."
        ),
        "recognize": (
            "Piloty Beninca To.Go mają wydłużoną, prostokątną obudowę z napisem TO.GO lub "
            "logo Beninca. Oznaczenie modelu, np. 2VA albo 2WV, znajduje się zwykle na "
            "tylnej ściance lub na płytce po zdjęciu klapki baterii. Pomocna jest też "
            "naklejka na napędzie albo na obudowie centrali, gdzie producent podaje model "
            "urządzenia. Kolor przycisków bywa różny w zależności od wersji, więc nie "
            "warto opierać się tylko na wyglądzie."
        ),
        "prog_intro": (
            "Pilot Beninca To.Go zapisuje się w pamięci odbiornika, a sposób zależy "
            "od wersji systemu w Twojej bramie."
        ),
        "replace_answer": (
            "Zastąpi go, jeśli Twój odbiornik obsługuje ten typ pilota To.Go. Seria To.Go "
            "ma wersje o różnym kodowaniu (np. 2VA i wycofany 2WV), dlatego najpierw "
            "sprawdź oznaczenie na starym pilocie albo napędzie. Możesz też wysłać zdjęcie "
            f"lub zadzwonić: {PHONE}."
        ),
    },
    {
        "service_id": 660,
        "compatible": "beninca",
        "label": "Beninca To.Go 2VA",
        "meta_label": "Beninca To.Go 2VA 433,92 MHz",
        "name": "Pilot do bramy Beninca To.Go 2VA – 433,92 MHz",
        "slug": "pilot-beninca-togo-2va",
        "sku": "PB-BENINCA-TOGO-2VA",
        "color": "czarny z zielonymi przyciskami",
        "specs": [
            ("Do napędów", "Beninca (TO.GO 2VA)"),
            ("Częstotliwość", "433,92 MHz"),
            ("Typ kodu", "zmienny (ARC lub HCS)"),
            ("Liczba przycisków", "2"),
            ("Kolor", "czarny, zielone przyciski"),
        ],
        "battery": None,
        "sources": "beninca_togo",
        "short": "Pilot Beninca To.Go 2VA: 2 przyciski, 433,92 MHz, kod zmienny. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot Beninca To.Go 2VA 433,92 MHz z kodem zmiennym za {price} zł. Sprawdź zgodność z odbiornikiem i jak dodać pilota. Wysyłka lub odbiór w Rybnej.",
        "intro": (
            "Pilot Beninca To.Go 2VA to nadajnik z dwoma zielonymi przyciskami, "
            "przeznaczony do bram wjazdowych i garażowych z automatyką Beninca. Model "
            "TO.GO 2VA pracuje na częstotliwości 433,92 MHz z kodem zmiennym – według "
            "producenta może nadawać w kodowaniu ARC albo HCS. Przyda się jako kolejny "
            "pilot w rodzinie, zapasowy egzemplarz do drugiego auta albo zastępstwo za "
            "zgubiony pilot. Dwa przyciski obsłużą dwie bramy lub bramę i furtkę, jeśli "
            "odbiornik ma dwa kanały."
        ),
        "compat": (
            "Pilot jest przeznaczony do instalacji, w których pracują piloty TO.GO 2VA. "
            "Beninca podaje, że ten model zastąpił wycofany TO.GO 2WV, a wśród "
            "odbiorników współpracujących wymienia m.in. zewnętrzny ONE2WB i wtykowy "
            "ONE2WI. Odbiornik może też być wbudowany w centralę napędu. Kod stały nie "
            "jest w tym modelu obsługiwany, więc nie zastąpi on starszych pilotów na kod "
            "stały. Przy wątpliwościach wyślij zdjęcie odbiornika lub pilota."
        ),
        "recognize": (
            "TO.GO 2VA ma czarną obudowę z logo Beninca i dwa przyciski. Nazwa modelu "
            "jest zwykle nadrukowana na tylnej ściance lub widoczna po zdjęciu klapki "
            "baterii. Na naklejce znamionowej napędu albo odbiornika sprawdzisz "
            "producenta i częstotliwość – powinno to być 433,92 MHz. Jeśli na Twoim "
            "pilocie jest oznaczenie 2WV, to starsza wersja i warto to zaznaczyć przy "
            "zamówieniu."
        ),
        "prog_intro": "Pilot Beninca To.Go 2VA trzeba zapisać w pamięci odbiornika Twojej bramy.",
        "replace_answer": (
            "Tak, jeśli obecny pilot to TO.GO 2VA albo inny pilot na 433,92 MHz z kodem "
            "zmiennym obsługiwany przez Twój odbiornik Beninca. Nie zastąpi pilota na kod "
            "stały ani pilotów innych marek. Gdy nie masz pewności, wyślij zdjęcie starego "
            f"pilota albo zadzwoń: {PHONE}."
        ),
    },
    {
        "service_id": 653,
        "compatible": "came",
        "label": "CAME SPACE",
        "meta_label": "CAME SPACE 2-kanałowy",
        "name": "Pilot do bramy CAME SPACE 2-kanałowy",
        "slug": "pilot-came-space",
        "sku": "PB-CAME-025",
        "color": "czarny",
        "specs": [
            ("Do napędów", "CAME"),
            ("Oznaczenie na obudowie", "SPACE"),
            ("Liczba przycisków", "2"),
            ("Kolor", "czarny"),
        ],
        "battery": None,
        "sources": None,
        "copy_photos": True,
        "short": "Pilot do napędów CAME z napisem SPACE, 2 przyciski. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot do bram CAME SPACE z 2 przyciskami za {price} zł. Sprawdź zgodność z napędem CAME i jak dodać pilota. Wysyłka, odbiór lub kodowanie w Rybnej.",
        "intro": (
            "Pilot CAME SPACE ma owalną, czarną obudowę z dwoma okrągłymi przyciskami "
            "i napisem SPACE w dolnej części. Jest przeznaczony do bram wjazdowych "
            "i garażowych z napędami CAME. Kształt z zaokrąglonym spodem wygodnie leży "
            "w dłoni i mieści się w kieszeni razem z kluczami. Zanim go zamówisz, "
            "sprawdź, jaki pilot masz obecnie, bo CAME stosuje w swoich pilotach różne "
            "systemy radiowe, a od nich zależy, czy odbiornik przyjmie nowy nadajnik."
        ),
        "compat": (
            "CAME produkuje piloty pracujące w różnych systemach – na przykład popularny "
            "TOP-432NA działa na 433,92 MHz z kodem stałym, a inne serie korzystają "
            "z innych rozwiązań. Zgodność tego pilota zależy więc od odbiornika w Twoim "
            "napędzie. Najprościej porównać go z obecnym pilotem albo podać mi model "
            "napędu z naklejki znamionowej. Jeśli przyślesz zdjęcie, sprawdzę, czy ten "
            "pilot będzie pasował, zanim złożysz zamówienie."
        ),
        "recognize": (
            "Piloty CAME mają zwykle logo producenta na przodzie obudowy, a nazwę modelu – "
            "np. TOP-432NA – na tylnej ściance lub pod klapką baterii. Ten pilot "
            "rozpoznasz po owalnym kształcie, dwóch okrągłych przyciskach i napisie SPACE. "
            "Model napędu odczytasz z naklejki na jego obudowie albo na skrzynce centrali "
            "sterującej. Tam często jest też podana częstotliwość radia."
        ),
        "prog_intro": "Pilot CAME SPACE trzeba zapisać w pamięci odbiornika Twojej bramy.",
        "replace_answer": (
            "To zależy od systemu, w którym działa Twój obecny pilot. CAME stosuje różne "
            "systemy radiowe, a model, do którego ten pilot jest przeznaczony, muszę "
            "potwierdzić. Wyślij mi zdjęcie starego pilota lub naklejki z napędu albo "
            f"zadzwoń: {PHONE} – sprawdzę przed zakupem."
        ),
    },
    {
        "service_id": 658,
        "compatible": "came",
        "label": "CAME TOP-432NA",
        "meta_label": "CAME TOP-432NA 433,92 MHz",
        "name": "Pilot do bramy CAME TOP-432NA – 433,92 MHz",
        "slug": "pilot-came-top-432na",
        "sku": "PB-CAME-TOP432NA",
        "color": "szary",
        "specs": [
            ("Do napędów", "CAME (seria TOP)"),
            ("Częstotliwość", "433,92 MHz"),
            ("Typ kodu", "stały"),
            ("Liczba przycisków", "2"),
            ("Kolor", "szary"),
        ],
        "battery": None,
        "sources": "came_top432na",
        "short": "Pilot CAME TOP-432NA: 2 przyciski, 433,92 MHz, kod stały. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot CAME TOP-432NA 433,92 MHz z kodem stałym za {price} zł. Sprawdź zgodność z odbiornikiem CAME i jak dodać pilota. Wysyłka lub odbiór w Rybnej.",
        "intro": (
            "Pilot CAME TOP-432NA to szary, dwuprzyciskowy nadajnik z otworem na kółko "
            "do kluczy. Jest przeznaczony do bram wjazdowych, garażowych i szlabanów "
            "z automatyką CAME, w których pracują piloty serii TOP na częstotliwości "
            "433,92 MHz. Model TOP-432NA nadaje kod stały, a każdy z dwóch przycisków "
            "może sterować innym urządzeniem. Sprawdzi się jako dodatkowy pilot dla "
            "domownika albo następca zgubionego egzemplarza."
        ),
        "compat": (
            "Piloty TOP-432NA współpracują według sprzedawców z odbiornikami serii TOP "
            "firmy CAME, m.in. RE432, RBE4N i RBE41, oraz z kartami radiowymi AF43S "
            "montowanymi w centralach. Ponieważ to kod stały, odbiornik musi pracować "
            "w tym trybie – piloty CAME z kodem zmiennym to inny system. Jeśli nie wiesz, "
            "co masz w skrzynce sterownika, przyślij zdjęcie, a pomogę to ustalić."
        ),
        "recognize": (
            "TOP-432NA ma jasnoszarą obudowę, dwa przyciski w górnej części i logo CAME "
            "na dole, przy otworze na kółko. Oznaczenie TOP-432NA oraz częstotliwość "
            "433,92 MHz znajdziesz zwykle na tylnej ściance albo pod klapką baterii. "
            "Sprawdź też naklejkę na centrali sterującej – jeśli jest na niej karta "
            "radiowa AF43S lub odbiornik serii TOP, to dobry znak."
        ),
        "prog_intro": (
            "Pilot CAME TOP-432NA musi zostać zapisany w odbiorniku pracującym z kodem stałym."
        ),
        "replace_answer": (
            "Tak, jeśli Twój obecny pilot to CAME TOP-432NA albo inny pilot serii TOP na "
            "433,92 MHz z kodem stałym. Nie zastąpi pilotów CAME z kodem zmiennym ani "
            "pilotów innych marek. W razie wątpliwości wyślij zdjęcie starego pilota "
            f"lub zadzwoń: {PHONE}."
        ),
    },
    {
        "service_id": 654,
        "compatible": "faac",
        "label": "FAAC Fix",
        "meta_label": "FAAC Fix 2-kanałowy",
        "name": "Pilot do bramy FAAC Fix 2-kanałowy",
        "slug": "pilot-faac-fix",
        "sku": "PB-FAAC-FIX",
        "color": "czarny",
        "specs": [
            ("Do napędów", "FAAC"),
            ("Liczba przycisków", "2 (duży i mały)"),
            ("Kolor", "czarny"),
        ],
        "battery": None,
        "sources": None,
        "short": "Pilot do napędów FAAC w czarnej obudowie z dwoma przyciskami. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot do bram FAAC Fix z 2 przyciskami za {price} zł. Sprawdź zgodność z napędem FAAC i jak dodać pilota. Wysyłka, odbiór lub kodowanie w Rybnej.",
        "intro": (
            "Pilot FAAC Fix ma zwartą, czarną obudowę z fakturą, jeden duży i jeden mały "
            "przycisk oraz diodę w rogu. Jest przeznaczony do bram wjazdowych i garażowych "
            "z napędami FAAC. Duży przycisk łatwo wyczuć palcem, więc pilota wygodnie "
            "używa się w samochodzie bez patrzenia. Ponieważ FAAC stosuje piloty na "
            "różnych częstotliwościach i z różnym kodowaniem, przed zamówieniem ustal, "
            "w jakim systemie działa Twoja brama."
        ),
        "compat": (
            "W ofercie FAAC są piloty pracujące na 433 MHz i na 868 MHz, z kodem stałym "
            "albo zmiennym SLH. Pilot z innego pasma lub z innym kodowaniem nie zostanie "
            "przyjęty przez odbiornik, dlatego zgodność trzeba potwierdzić dla konkretnej "
            "instalacji. Najprościej porównać go z obecnym pilotem albo odczytać model "
            "odbiornika z naklejki w skrzynce sterownika. Przyślij mi zdjęcie – sprawdzę, "
            "czy ten pilot będzie pasował."
        ),
        "recognize": (
            "Piloty FAAC mają zwykle logo producenta na obudowie, a nazwę modelu "
            "i częstotliwość – na tylnej ściance lub na płytce pod klapką baterii. "
            "Oznaczenia w rodzaju 433 albo 868 i skrót SLH wskazują pasmo i typ kodu. "
            "Ten pilot poznasz po jednym dużym i jednym małym przycisku w czarnej, "
            "chropowatej obudowie. Model napędu znajdziesz na naklejce znamionowej."
        ),
        "prog_intro": "Pilot FAAC Fix trzeba zapisać w pamięci odbiornika Twojej bramy.",
        "replace_answer": (
            "To zależy od systemu Twojej bramy. FAAC ma piloty na 433 i 868 MHz, z kodem "
            "stałym i zmiennym, a system, do którego ten pilot jest przeznaczony, muszę "
            "potwierdzić. Wyślij zdjęcie starego pilota lub naklejki z napędu albo "
            f"zadzwoń: {PHONE}."
        ),
    },
    {
        "service_id": 657,
        "compatible": "faac",
        "label": "FAAC XT4 868 SLH LR",
        "meta_label": "FAAC XT4 868 SLH LR",
        "name": "Pilot do bramy FAAC XT4 868 SLH LR",
        "slug": "pilot-faac-xt4-868-slh-lr",
        "sku": "PB-FAAC-XT4-868",
        "color": "czarny",
        "specs": [
            ("Do napędów", "FAAC (system SLH 868)"),
            ("Częstotliwość", "868,35 MHz"),
            ("Typ kodu", "zmienny SLH"),
            ("Liczba kanałów", "4"),
            ("Kolor", "czarny"),
        ],
        "battery": None,
        "sources": "faac_xt4",
        "short": "Pilot FAAC XT4 868 SLH LR: 4 kanały, 868,35 MHz, kod SLH. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot FAAC XT4 868 SLH LR, 4 kanały, za {price} zł. Sprawdź zgodność z odbiornikiem FAAC 868 i jak dodać pilota do bramy. Wysyłka lub kodowanie w Rybnej.",
        "intro": (
            "Pilot FAAC XT4 868 SLH LR to czarny, czterokanałowy nadajnik do bram "
            "wjazdowych i garażowych z automatyką FAAC. Model XT4 868 SLH LR pracuje "
            "według deklaracji producenta na częstotliwości 868,35 MHz i nadaje kod "
            "zmienny SLH, a skrót LR oznacza wersję o zwiększonym zasięgu. Cztery kanały "
            "pozwalają sterować z jednego pilota np. bramą wjazdową, garażową i furtką, "
            "jeśli instalacja to obsługuje."
        ),
        "compat": (
            "Piloty XT4 868 SLH LR współpracują z odbiornikami FAAC obsługującymi kod SLH "
            "w paśmie 868 MHz – sprzedawcy wymieniają m.in. odbiorniki RP 868, XR2 868 C "
            "i XF 868. Pilot nie zadziała w bramie, której odbiornik pracuje na 433 MHz, "
            "bo to inne pasmo. Jeśli nie wiesz, jaki odbiornik masz w skrzynce "
            "sterownika, przyślij zdjęcie jego naklejki – pomogę to ustalić."
        ),
        "recognize": (
            "XT4 868 SLH LR ma płaską, prostokątną obudowę z czterema przyciskami "
            "rozmieszczonymi na okręgu i logo FAAC. Na tylnej ściance lub pod klapką "
            "baterii jest nazwa modelu i częstotliwość 868. Oznaczenie SLH mówi, że to "
            "kod zmienny. Na odbiorniku albo na karcie radiowej w centrali szukaj napisu "
            "868 – jeśli widzisz 433, potrzebny jest inny pilot."
        ),
        "prog_intro": (
            "Pilot FAAC XT4 868 SLH LR trzeba zapisać w odbiorniku FAAC pracującym "
            "na 868 MHz z kodem SLH."
        ),
        "replace_answer": (
            "Tak, jeśli Twój obecny pilot to FAAC XT2 lub XT4 868 SLH (także w wersji LR), "
            "a odbiornik pracuje na 868 MHz z kodem SLH. Nie zastąpi pilotów FAAC na "
            "433 MHz ani z kodem stałym. W razie wątpliwości wyślij zdjęcie starego pilota "
            f"lub zadzwoń: {PHONE}."
        ),
    },
    {
        "service_id": 655,
        "compatible": "nice",
        "label": "Nice Flor-S",
        "meta_label": "Nice Flor-S 433,92 MHz",
        "name": "Pilot do bramy Nice Flor-S – 433,92 MHz",
        "slug": "pilot-nice-flor-s",
        "sku": "PB-NICE-FLOR-005",
        "color": "czarny z niebieskimi przyciskami",
        "specs": [
            ("Do napędów", "Nice (system Flor)"),
            ("Częstotliwość", "433,92 MHz"),
            ("Typ kodu", "zmienny Flor"),
            ("Liczba przycisków", "4"),
            ("Kolor", "czarny, niebieskie przyciski"),
        ],
        "battery": None,
        "sources": "nice_flor",
        "short": "Pilot Nice Flor-S: 4 przyciski, 433,92 MHz, kod zmienny Flor. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot Nice Flor-S 433,92 MHz z 4 przyciskami za {price} zł. Sprawdź, czy masz system Flor, a nie Smilo, i jak dodać pilota. Wysyłka lub kodowanie w Rybnej.",
        "intro": (
            "Pilot Nice Flor-S to czarny nadajnik z czterema niebieskimi przyciskami "
            "i półprzezroczystą końcówką, przeznaczony do bram wjazdowych i garażowych "
            "z automatyką Nice pracującą w systemie Flor. Piloty Flor-S nadają na "
            "częstotliwości 433,92 MHz kod zmienny Flor. Cztery przyciski obsłużą kilka "
            "urządzeń, np. bramę wjazdową, garażową i furtkę. Sprawdzi się jako dodatkowy "
            "pilot albo następca zgubionego."
        ),
        "compat": (
            "Piloty Flor-S współpracują według sprzedawców z odbiornikami Nice systemu "
            "Flor, m.in. FLOX2R i FLOXI2R, a także z odbiornikami SMXI, OX2 czy OXIBD. "
            "Uwaga: system Flor to nie to samo co Nice Smilo – piloty obu systemów nie są "
            "zamienne. Jeśli Twój obecny pilot jest okrągły, z otworem na palec, to "
            "prawdopodobnie Smilo i potrzebujesz innego modelu. Przy wątpliwościach "
            "przyślij zdjęcie pilota lub odbiornika."
        ),
        "recognize": (
            "Nice Flor-S ma wydłużoną obudowę z przyciskami ułożonymi w kwadrat i logo "
            "Nice. Nazwa modelu, np. FLO2R-S lub FLO4R-S, znajduje się zwykle na tylnej "
            "ściance lub pod klapką baterii. Na odbiorniku albo centrali szukaj oznaczeń "
            "zaczynających się od FLOX lub OX. Częstotliwość 433,92 MHz bywa podana na "
            "tabliczce znamionowej odbiornika."
        ),
        "prog_intro": "Pilot Nice Flor-S trzeba zapisać w pamięci odbiornika systemu Flor.",
        "replace_answer": (
            "Tak, jeśli Twój obecny pilot to Nice Flor-S (FLO2R-S, FLO4R-S) albo inny pilot "
            "systemu Flor na 433,92 MHz. Nie zastąpi pilota Nice Smilo ani pilotów innych "
            "marek. W razie wątpliwości wyślij zdjęcie starego pilota lub zadzwoń: "
            f"{PHONE}."
        ),
    },
    {
        "service_id": 652,
        "compatible": "nice",
        "label": "Nice Smilo",
        "meta_label": "Nice Smilo 433,92 MHz",
        "name": "Pilot do bramy Nice Smilo – 433,92 MHz",
        "slug": "pilot-nice-smilo",
        "sku": "PB-NICE-SMILO-002",
        "color": "czarny",
        "specs": [
            ("Do napędów", "Nice (system Smilo)"),
            ("Częstotliwość", "433,92 MHz"),
            ("Typ kodu", "zmienny"),
            ("Liczba przycisków", "4"),
            ("Kolor", "czarny"),
        ],
        "battery": None,
        "sources": "nice_smilo",
        "short": "Pilot Nice Smilo: okrągła obudowa, 4 przyciski, 433,92 MHz. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot Nice Smilo 433,92 MHz z 4 przyciskami za {price} zł. Sprawdź zgodność z odbiornikiem Smilo i jak dodać pilota. Wysyłka lub odbiór w Rybnej.",
        "intro": (
            "Pilot Nice Smilo ma charakterystyczną, okrągłą obudowę z czterema "
            "przyciskami i dużym otworem na palec lub kółko do kluczy. Jest przeznaczony "
            "do bram wjazdowych i garażowych z automatyką Nice pracującą w systemie "
            "Smilo, który działa na częstotliwości 433,92 MHz z kodem zmiennym. Cztery "
            "przyciski pozwalają sterować kilkoma urządzeniami z jednego pilota. Przyda "
            "się jako kolejny pilot w domu albo zastępstwo za zgubiony."
        ),
        "compat": (
            "System Nice Smilo obejmuje piloty dwu- i czterokanałowe (SM2, SM4) oraz "
            "odbiorniki tej serii, np. uniwersalny SMX2 i wtykowy SMXIS. Pilot jest "
            "przeznaczony do instalacji, w których działają piloty Smilo. Pamiętaj, że "
            "Smilo i Nice Flor to różne systemy – pilot jednego nie zadziała "
            "z odbiornikiem drugiego, choć oba pochodzą od Nice. Jeśli nie wiesz, który "
            "masz, wyślij zdjęcie starego pilota."
        ),
        "recognize": (
            "Pilot Smilo łatwo rozpoznać po okrągłym kształcie z wycięciem na palec – "
            "to wygląd niespotykany w innych seriach Nice. Na tylnej ściance znajdziesz "
            "oznaczenie SM2 lub SM4 i logo Nice. Na odbiorniku albo w centrali szukaj "
            "oznaczeń zaczynających się od SMX. Częstotliwość 433,92 MHz bywa nadrukowana "
            "na tabliczce znamionowej odbiornika."
        ),
        "prog_intro": "Pilot Nice Smilo trzeba zapisać w pamięci odbiornika systemu Smilo.",
        "replace_answer": (
            "Tak, jeśli Twój obecny pilot to Nice Smilo (SM2 lub SM4), a odbiornik pracuje "
            "w systemie Smilo na 433,92 MHz. Nie zastąpi pilota Nice Flor ani pilotów "
            f"innych marek. W razie wątpliwości wyślij zdjęcie lub zadzwoń: {PHONE}."
        ),
    },
    {
        "service_id": 661,
        "compatible": "somfy",
        "label": "Somfy",
        "meta_label": "Somfy 2-kanałowy",
        "name": "Pilot do bramy Somfy 2-kanałowy",
        "slug": "pilot-somfy",
        "sku": "PB-SOMFY-001",
        "color": "czarny",
        "specs": [
            ("Do napędów", "Somfy"),
            ("Liczba przycisków", "2"),
            ("Kolor", "czarny"),
        ],
        "battery": None,
        "sources": None,
        "short": "Pilot do napędów Somfy, czarny, z dwoma przyciskami. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot do bram Somfy z 2 przyciskami za {price} zł. Sprawdź, czy masz system RTS czy io, i jak dodać pilota. Wysyłka, odbiór lub kodowanie w Rybnej.",
        "intro": (
            "Pilot Somfy to czarny nadajnik z dwoma przyciskami w okrągłym zagłębieniu "
            "i otworem na kółko do kluczy. Jest przeznaczony do bram wjazdowych "
            "i garażowych z napędami Somfy. Dwa przyciski obsłużą np. bramę wjazdową "
            "i garażową, jeśli Twoja instalacja ma dwa kanały. Zanim go zamówisz, "
            "ustal, w jakim systemie radiowym pracuje Twój napęd – od tego zależy, czy "
            "pilot zostanie przyjęty przez odbiornik."
        ),
        "compat": (
            "Somfy stosuje w automatyce dwa różne systemy radiowe: RTS oraz "
            "io-homecontrol. Piloty jednego systemu nie współpracują z odbiornikami "
            "drugiego, więc sama marka napędu nie wystarczy. System, do którego "
            "przeznaczony jest ten pilot, potwierdzę na podstawie Twojego obecnego pilota "
            "albo naklejki z napędu. Wyślij mi zdjęcie, a sprawdzę zgodność przed "
            "zakupem – to oszczędzi Ci zwrotu."
        ),
        "recognize": (
            "Piloty Somfy mają zwykle logo producenta na obudowie, a na tylnej ściance "
            "nazwę modelu i oznaczenie systemu – RTS albo io. To samo oznaczenie zwykle "
            "widnieje na naklejce znamionowej napędu lub odbiornika. Jeśli na Twoim "
            "starym pilocie lub napędzie jest napis io, a nie RTS, koniecznie zaznacz to "
            "przy kontakcie ze mną. Sam kształt obudowy nie wystarczy do rozpoznania "
            "systemu."
        ),
        "prog_intro": "Pilot Somfy trzeba zapisać w pamięci odbiornika Twojej bramy.",
        "replace_answer": (
            "To zależy od systemu radiowego Twojego napędu – Somfy ma systemy RTS "
            "i io-homecontrol, które nie są zamienne. System tego pilota muszę "
            "potwierdzić. Wyślij zdjęcie starego pilota lub naklejki z napędu albo "
            f"zadzwoń: {PHONE}."
        ),
    },
    {
        "service_id": 663,
        "compatible": "hormann",
        "label": "Hörmann 2-kanałowy",
        "meta_label": "Hörmann 2-kanałowy",
        "name": "Pilot do bramy Hörmann 2-kanałowy",
        "slug": "pilot-hormann-2-kanalowy",
        "sku": "PB-HORMANN-001",
        "color": "szary",
        "specs": [
            ("Do napędów", "Hörmann"),
            ("Liczba przycisków", "2"),
            ("Kolor", "szary"),
        ],
        "battery": None,
        "sources": "hormann_bisecur",
        "short": "Pilot do napędów Hörmann: szara obudowa, 2 przyciski. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot do bram Hörmann 2-kanałowy za {price} zł. Sprawdź, czy masz system 868 MHz czy BiSecur, i jak dodać pilota. Wysyłka lub odbiór osobisty w Rybnej.",
        "intro": (
            "Pilot Hörmann 2-kanałowy to wąski, szary nadajnik z dwoma przyciskami "
            "i kółkiem do kluczy. Jest przeznaczony do bram garażowych i wjazdowych "
            "z napędami Hörmann. Dzięki smukłej obudowie łatwo nosić go przy kluczach "
            "albo trzymać w schowku samochodu. Hörmann przez lata stosował kilka systemów "
            "radiowych, dlatego przed zamówieniem trzeba ustalić, który pracuje w Twojej "
            "bramie."
        ),
        "compat": (
            "Napędy Hörmann korzystają z różnych systemów: starszego 40 MHz, 868 MHz "
            "z kodem stałym oraz nowszego BiSecur na 868 MHz z szyfrowaniem. Nie są one "
            "wzajemnie zamienne – np. piloty BiSecur według instrukcji Hörmann nie działają "
            "z systemami 40 MHz. System, do którego przeznaczony jest ten pilot, "
            "potwierdzę na podstawie Twojego obecnego pilota albo naklejki z napędu. "
            "Przyślij zdjęcie, a sprawdzę zgodność przed zakupem."
        ),
        "recognize": (
            "Piloty Hörmann mają zwykle logo na obudowie, a na tylnej ściance oznaczenie "
            "modelu, np. HSM2, HSE2 albo HSE 4 BS, i częstotliwość. Według Hörmann "
            "starszy system 868 MHz z kodem stałym poznasz m.in. po szarych pilotach "
            "z niebieskimi przyciskami. Piloty BiSecur mają w nazwie BS. Model napędu, "
            "np. ProMatic lub SupraMatic, odczytasz z naklejki na napędzie."
        ),
        "prog_intro": "Pilot Hörmann 2-kanałowy trzeba zapisać w pamięci odbiornika lub napędu.",
        "replace_answer": (
            "To zależy od systemu Twojej bramy – Hörmann ma systemy 40 MHz, 868 MHz "
            "z kodem stałym i BiSecur, które nie są wzajemnie zamienne. System tego "
            "pilota muszę potwierdzić. Wyślij zdjęcie starego pilota lub zadzwoń: "
            f"{PHONE}."
        ),
    },
    {
        "service_id": 664,
        "compatible": "hormann",
        "label": "Hörmann 4-kanałowy",
        "meta_label": "Hörmann 4-kanałowy",
        "name": "Pilot do bramy Hörmann 4-kanałowy",
        "slug": "pilot-hormann-4-kanalowy",
        "sku": "PB-HORMANN-006",
        "color": "czarny z niebieskimi przyciskami",
        "specs": [
            ("Do napędów", "Hörmann"),
            ("Liczba przycisków", "4"),
            ("Kolor", "czarny, niebieskie przyciski"),
        ],
        "battery": None,
        "sources": "hormann_bisecur",
        "short": "Pilot do napędów Hörmann: 4 niebieskie przyciski w układzie krzyża. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot do bram Hörmann 4-kanałowy za {price} zł. Sprawdź system radiowy swojej bramy i jak dodać pilota. Wysyłka, odbiór osobisty lub kodowanie w Rybnej.",
        "intro": (
            "Pilot Hörmann 4-kanałowy ma czarną obudowę i cztery niebieskie przyciski "
            "ułożone w krzyż. Cztery kanały pozwalają sterować np. bramą wjazdową, "
            "garażową i dodatkowymi urządzeniami z jednego pilota, jeśli instalacja to "
            "obsługuje. Jest przeznaczony do napędów Hörmann. Przed zamówieniem ustal, "
            "w jakim systemie pracuje Twoja brama, bo Hörmann stosował kilka rozwiązań "
            "radiowych, które nie są ze sobą zgodne."
        ),
        "compat": (
            "Hörmann stosował kilka systemów radiowych: 40 MHz, 868 MHz z kodem stałym "
            "i BiSecur na 868 MHz. Systemy te nie są zamienne, a nowoczesne napędy "
            "z odbiornikiem BiSecur przyjmują piloty BiSecur. System, do którego "
            "przeznaczony jest ten pilot, potwierdzę na podstawie Twojego obecnego pilota "
            "albo naklejki z napędu. Wyślij zdjęcie – sprawdzę zgodność, zanim zamówisz."
        ),
        "recognize": (
            "Czterokanałowe piloty Hörmann, np. HSM4 lub HSE 4 BS, mają zwykle logo "
            "producenta i oznaczenie modelu na tylnej ściance. Według Hörmann starszy "
            "system 868 MHz z kodem stałym rozpoznasz m.in. po pilotach z niebieskimi "
            "przyciskami, a piloty BiSecur mają w nazwie BS. Model napędu odczytasz "
            "z naklejki znamionowej na napędzie garażowym lub na centrali."
        ),
        "prog_intro": (
            "Pilot Hörmann 4-kanałowy trzeba zapisać w pamięci odbiornika lub napędu, "
            "osobno dla każdego przycisku, którego chcesz używać."
        ),
        "replace_answer": (
            "To zależy od systemu Twojej bramy – Hörmann ma systemy 40 MHz, 868 MHz "
            "z kodem stałym i BiSecur, które nie są wzajemnie zamienne. System tego "
            "pilota muszę potwierdzić. Wyślij zdjęcie starego pilota lub zadzwoń: "
            f"{PHONE}."
        ),
    },
    {
        "service_id": 662,
        "compatible": "hormann",
        "label": "Hörmann HSE 4 BiSecur",
        "meta_label": "Hörmann HSE 4 BiSecur",
        "name": "Pilot do bramy Hörmann HSE 4 BiSecur – 868 MHz",
        "slug": "pilot-hormann-hse-4-bisecur",
        "sku": "PB-HORMANN-HSE4-BS",
        "color": "czarny",
        "specs": [
            ("Do napędów", "Hörmann (system BiSecur)"),
            ("Częstotliwość", "868 MHz"),
            ("Typ kodu", "BiSecur (szyfrowany)"),
            ("Liczba przycisków", "4"),
            ("Kolor", "czarny"),
        ],
        "battery": None,
        "sources": "hormann_bisecur",
        "short": "Pilot Hörmann HSE 4 BiSecur: 4 przyciski, 868 MHz, system BiSecur. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot Hörmann HSE 4 BiSecur 868 MHz za {price} zł. Sprawdź zgodność z napędem BiSecur i jak dodać pilota. Wysyłka, odbiór lub kodowanie w Rybnej.",
        "intro": (
            "Pilot Hörmann HSE 4 BiSecur to czarny, czteroprzyciskowy nadajnik do bram "
            "garażowych i wjazdowych z napędami Hörmann pracującymi w systemie BiSecur. "
            "Model HSE 4 BS działa na częstotliwości 868 MHz i według producenta "
            "korzysta z szyfrowania 128-bitowego. Cztery przyciski pozwalają sterować "
            "kilkoma bramami lub urządzeniami z jednego pilota. Przyda się jako kolejny "
            "pilot w domu albo następca zgubionego."
        ),
        "compat": (
            "Piloty BiSecur współpracują według Hörmann z napędami wyposażonymi "
            "w odbiornik BiSecur 868 MHz, m.in. z serii ProMatic, SupraMatic, RotaMatic, "
            "VersaMatic i LineaMatic. Instrukcja producenta zaznacza, że piloty te nie "
            "działają z systemami 40 MHz ani 433 MHz. Jeśli Twój napęd jest starszy, "
            "przyślij zdjęcie naklejki – sprawdzę, czy ten pilot będzie pasował."
        ),
        "recognize": (
            "HSE 4 BS ma wydłużoną, czarną obudowę z czterema przyciskami wokół środka "
            "i logo Hörmann. Skrót BS w nazwie oznacza BiSecur. Na naklejce znamionowej "
            "napędu sprawdź model i informację o odbiorniku – nowsze napędy Hörmann "
            "z BiSecur mają to oznaczenie na tabliczce lub w instrukcji. Starsze piloty "
            "868 MHz bez BiSecur to inny system."
        ),
        "prog_intro": (
            "Pilot Hörmann HSE 4 BiSecur trzeba zapisać w napędzie lub odbiorniku "
            "z systemem BiSecur."
        ),
        "replace_answer": (
            "Tak, jeśli Twój obecny pilot to Hörmann z systemem BiSecur (np. HSE 2 BS, "
            "HSE 4 BS), a napęd ma odbiornik BiSecur 868 MHz. Nie zastąpi pilotów 40 MHz "
            "ani 433 MHz. Przy starszym systemie 868 MHz bez BiSecur najpierw wyślij "
            f"zdjęcie pilota lub zadzwoń: {PHONE}."
        ),
    },
    {
        # Zdjęcie od właściciela (plik w gate_remote_images/), bez pozycji usługowej.
        "image_file": "pilot-wisniowski-4-kanalowy.webp",
        "compatible": "wisniowski",
        "label": "Wiśniowski 4-kanałowy",
        "meta_label": "Wiśniowski 4-kanałowy 433 MHz",
        "name": "Pilot do bramy Wiśniowski 4-kanałowy – 433,92 MHz",
        "slug": "pilot-wisniowski-4-kanalowy",
        "sku": "PB-WISNIOWSKI-4K433",
        "color": "czarny z chromowaną ramką",
        "specs": [
            ("Do napędów", "Wiśniowski: ST1, ST2, Optimum, Cover, Pulsar, 4k433"),
            ("Nie współpracuje z", "napędami Wiśniowski MIDO"),
            ("Częstotliwość", "433,92 MHz"),
            ("Typ kodu", "zmienny (rolling code)"),
            ("Liczba przycisków", "4"),
            ("Zasilanie", "bateria CR2032 (3 V)"),
            ("Kolor", "czarny, chromowana ramka"),
            ("W zestawie", "skórzana zawieszka z kółkiem na klucze"),
        ],
        "battery": "CR2032 (3 V)",
        "sources": "wisniowski_4k",
        "short": "Pilot 4-kanałowy do napędów Wiśniowski ST1, ST2, Optimum, Cover i Pulsar: 433,92 MHz, kod zmienny. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot do bramy Wiśniowski 4-kanałowy 433,92 MHz za {price} zł: ST1, ST2, Optimum, Cover, Pulsar, 4k433. Kod zmienny. Wysyłka lub kodowanie w Rybnej.",
        "intro": (
            "Pilot Wiśniowski 4-kanałowy to kompaktowy nadajnik do bram garażowych "
            "i wjazdowych z automatyką Wiśniowski. Pracuje na częstotliwości 433,92 MHz "
            "z kodem zmiennym (rolling code), więc przy każdym naciśnięciu przycisku "
            "wysyła inny sygnał i nagranego kodu nie da się użyć ponownie. Cztery "
            "przyciski pozwalają sterować z jednego pilota np. bramą wjazdową, bramą "
            "garażową i furtką. Ma czarną obudowę z chromowaną ramką, diodę sygnalizującą "
            "nadawanie i skórzaną zawieszkę z kółkiem, więc wygodnie nosi się go przy "
            "kluczach. Sprawdzi się jako kolejny pilot dla domownika, zapas do drugiego "
            "samochodu albo następca zgubionego lub zniszczonego pilota."
        ),
        "compat": (
            "Pilot współpracuje z napędami i odbiornikami Wiśniowski z serii ST1, ST2, "
            "Optimum, Cover, Pulsar oraz z pilotami 4k433, a także z wybranymi modelami "
            "Lunar, U-Move i GO. Według dostawcy działa również z wieloma odbiornikami "
            "Eldrim, np. eL3V5Q. Nie współpracuje z napędami MIDO – jeśli masz taki napęd, "
            "ten pilot nie zadziała. Liczy się odbiornik zamontowany w Twojej instalacji, "
            "a nie sam napis Wiśniowski na bramie. Gdy nie wiesz, jaki masz system, "
            "wyślij mi zdjęcie naklejki z napędu albo obecnego pilota – sprawdzę "
            "zgodność przed zakupem."
        ),
        "recognize": (
            "Model napędu Wiśniowski znajdziesz na naklejce znamionowej na obudowie "
            "napędu albo centrali sterującej – szukaj oznaczeń ST1, ST2, Optimum, Cover "
            "lub Pulsar. Na starym pilocie sprawdź tylną ściankę i miejsce pod klapką "
            "baterii: często jest tam oznaczenie 4k433 albo częstotliwość 433 MHz. Jeśli "
            "na naklejce widnieje MIDO, wybierz inny pilot. Pilot zasila płaska bateria "
            "CR2032, którą łatwo kupić w każdym sklepie."
        ),
        "prog_intro": (
            "Pilot Wiśniowski 4-kanałowy trzeba zapisać w pamięci odbiornika Twojej "
            "bramy, osobno dla każdego przycisku, którego chcesz używać."
        ),
        "replace_answer": (
            "Tak, jeśli obecny pilot obsługuje napęd Wiśniowski z serii ST1, ST2, "
            "Optimum, Cover, Pulsar lub system 4k433 na 433,92 MHz. Nie zastąpi pilotów "
            "do napędów MIDO ani pilotów innych marek. W razie wątpliwości wyślij "
            f"zdjęcie starego pilota lub zadzwoń: {PHONE}."
        ),
    },
    {
        "image_file": "pilot-elmes-dwb100ht.webp",
        "compatible": "elmes",
        "label": "Elmes DWB100HT",
        "meta_label": "Elmes DWB100HT 433,92 MHz",
        "name": "Pilot do bramy Elmes DWB100HT 2-kanałowy – 433,92 MHz",
        "slug": "pilot-elmes-dwb100ht",
        "sku": "PB-ELMES-DWB100HT",
        "color": "czarny z zielonym i czerwonym przyciskiem",
        "specs": [
            ("Do urządzeń", "Elmes (odbiorniki i sterowniki radiowe)"),
            ("Częstotliwość", "433,92 MHz"),
            ("Typ kodu", "zmienny KEELOQ®"),
            ("Liczba przycisków", "2 (zielony i czerwony)"),
            ("Zasięg", "ok. 100 m w terenie otwartym"),
            ("Moc nadajnika", "3–5 mW"),
            ("Zasilanie", "bateria GP23A 12 V (w komplecie)"),
            ("Wymiary", "50 × 37 × 14 mm"),
            ("Kolor", "czarny"),
        ],
        "battery": "GP23A 12 V (w komplecie)",
        "sources": "elmes_dwb100ht",
        "short": "Pilot Elmes DWB100HT: 2 przyciski, 433,92 MHz, kod KEELOQ, zasięg ok. 100 m, bateria w komplecie. Cena {price} zł, wysyłka lub odbiór w Rybnej.",
        "meta_description": "Pilot Elmes DWB100HT 2-kanałowy 433,92 MHz z kodem KEELOQ za {price} zł. Do bram, szlabanów i odbiorników Elmes. Wysyłka, odbiór lub kodowanie w Rybnej.",
        "intro": (
            "Pilot Elmes DWB100HT to dwuprzyciskowy nadajnik radiowy z zielonym "
            "i czerwonym przyciskiem, przeznaczony do urządzeń polskiej firmy Elmes "
            "Elektronik. Najczęściej obsługuje bramy wjazdowe wspólnot mieszkaniowych, "
            "szlabany osiedlowe, bramy garażowe i inne urządzenia sterowane odbiornikiem "
            "Elmes. Pracuje na częstotliwości 433,92 MHz z kodem dynamicznie zmiennym "
            "KEELOQ® firmy Microchip: każde naciśnięcie przycisku wysyła nowy kod, a "
            "odbiornik nie przyjmie kodu użytego wcześniej, więc przechwycony sygnał "
            "nie otworzy bramy. Zasięg w terenie otwartym wynosi ok. 100 m. Pilot jest "
            "mały (50 × 37 × 14 mm), a bateria GP23A 12 V jest w komplecie."
        ),
        "compat": (
            "DWB100HT współpracuje wyłącznie z odbiornikami i sterownikami Elmes "
            "pracującymi w systemie KEELOQ na 433,92 MHz. Nie jest to pilot "
            "samokopiujący ani klonujący – nie skopiujesz do niego sygnału z innego "
            "pilota. Zanim zacznie działać, trzeba go zapisać w pamięci odbiornika, "
            "dlatego przed zakupem upewnij się, że masz do niego dostęp. W przypadku "
            "bramy wspólnoty lub szlabanu osiedlowego zwykle oznacza to kontakt "
            "z administratorem albo zarządcą. Jeśli nie wiesz, czy Twoje urządzenie to "
            "Elmes, wyślij zdjęcie obecnego pilota lub odbiornika."
        ),
        "recognize": (
            "Piloty Elmes mają zwykle logo producenta i oznaczenie modelu na obudowie "
            "albo na płytce widocznej po otwarciu pilota. DWB100HT rozpoznasz po "
            "czarnej obudowie z dwoma kwadratowymi przyciskami – zielonym u góry "
            "i czerwonym pod nim – oraz małą diodzie obok. Odbiorniki Elmes to "
            "niewielkie skrzynki montowane przy bramie lub szlabanie, z nazwą Elmes "
            "na naklejce. Jeśli Twój obecny pilot wygląda tak samo, to dobry trop."
        ),
        "prog_intro": (
            "Pilot Elmes DWB100HT trzeba zapisać w pamięci odbiornika Elmes, który "
            "steruje Twoją bramą lub szlabanem."
        ),
        "replace_answer": (
            "Tak, jeśli Twój obecny pilot działa z odbiornikiem Elmes w systemie "
            "KEELOQ 433,92 MHz – nowy DWB100HT trzeba jednak najpierw zapisać "
            "w odbiorniku, bo nie skopiuje on kodu ze starego pilota. Nie zadziała "
            "z urządzeniami innych marek. W razie wątpliwości wyślij zdjęcie pilota "
            f"lub zadzwoń: {PHONE}."
        ),
    },
]

# Folder ze zdjęciami pilotów, które nie mają pozycji usługowej („image_file”).
IMAGES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gate_remote_images")

# Poprzednie slugi (wersja z „-zamiennik”, online 2026-11-20) – przekierowania 301 we froncie.
OLD_SLUGS = {r["slug"]: f"{r['slug']}-zamiennik" for r in REMOTES if "service_id" in r}


# --- Budowanie treści ------------------------------------------------------------
def build_seo_text(remote, brand_name):
    specs = "".join(
        f"<li><strong>{name}:</strong> {value}</li>" for name, value in remote["specs"]
    )
    label = remote["label"]
    return (
        f"<p>{remote['intro']}</p>"
        f'<h2 class="mt-6 mb-2 text-xl font-semibold">Z jakimi napędami współpracuje {label}</h2>'
        f"<p>{remote['compat']}</p>"
        '<h2 class="mt-6 mb-2 text-xl font-semibold">Parametry</h2>'
        f'<ul class="list-disc pl-6">{specs}</ul>'
        '<h2 class="mt-6 mb-2 text-xl font-semibold">Jak sprawdzić, czy to Twój pilot</h2>'
        f"<p>{remote['recognize']}</p>"
        '<h2 class="mt-6 mb-2 text-xl font-semibold">Programowanie pilota</h2>'
        f"<p>{remote['prog_intro']} Dokładną kolejność czynności opisuje instrukcja "
        "Twojego napędu lub odbiornika – możesz zrobić to samodzielnie, korzystając "
        "z odpowiedzi w pytaniach poniżej. Możesz też przyjechać do punktu przy "
        f"{ADDRESS} ({HOURS}) albo wybrać wygodniejszą opcję: "
        f"{link(f'zaprogramuję pilota {brand_name} u Ciebie na miejscu')}.</p>"
    )


def build_faqs(remote, price):
    label = remote["label"]
    faqs = [
        (
            f"Jak dodać pilot {label} do odbiornika bramy?",
            f"Pilot {label} trzeba zapisać w pamięci odbiornika Twojej bramy. {SAFE_ANSWER}",
        ),
        (
            f"Jak skopiować pilot {label} z pilota na pilota?",
            "Procedura dodawania z działającego pilota różni się między wersjami pilotów "
            "i odbiorników, dlatego nie podaję tu sekwencji przycisków – błędna kolejność "
            "może niczego nie zapisać. Pewniejsze jest dodanie pilota przy odbiorniku. "
            f"{SAFE_ANSWER}",
        ),
        (f"Czy pilot {label} zastąpi mój stary pilot?", remote["replace_answer"]),
    ]
    if remote.get("battery"):
        faqs.append(
            (
                f"Jaka bateria jest w pilocie {label} i jak ją wymienić?",
                f"Pilot zasila bateria {remote['battery']}. Wymienisz ją po otwarciu "
                "obudowy lub klapki baterii – zwróć uwagę na biegunowość. Jeśli wolisz, "
                f"wymienię ją od ręki w punkcie przy {ADDRESS}.",
            )
        )
    faqs += [
        (
            f"Co zrobić, gdy pilot {label} przestał działać albo go zgubiłem?",
            "Gdy pilot przestał działać, najpierw wymień baterię i sprawdź, czy brama "
            "reaguje na inne piloty. Zgubiony pilot warto usunąć z pamięci odbiornika, "
            "żeby nikt nie otworzył nim bramy – w wielu odbiornikach oznacza to "
            "wyczyszczenie całej pamięci i ponowne dodanie pozostałych pilotów. Mogę to "
            f"zrobić u Ciebie: {link('pilot do bramy z dojazdem i programowaniem')}.",
        ),
        (
            f"Czy cena {price} zł obejmuje zaprogramowanie pilota {label}?",
            f"Nie, {price} zł to cena samego pilota. Zaprogramujesz go samodzielnie "
            f"według instrukcji napędu, w punkcie przy {ADDRESS} ({HOURS}) albo "
            "w ramach usługi z dojazdem. Pilota wyślę w 1–3 dni robocze lub odbierzesz "
            "go osobiście w Rybnej.",
        ),
    ]
    return faqs
