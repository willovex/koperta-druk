# Koperta — Drukowanie Adresów

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/Willovex)

> Wersja: **1.0.0** | Ostatnia aktualizacja: 2026-05-31

Lokalny addon Home Assistant do przygotowywania i drukowania adresów na kopertach z okienkiem.  
Obsługuje popularne formaty kopert polskich i niemieckich z podglądem A4 w czasie rzeczywistym.

Zamiast ręcznie pisać adres na kopercie albo kombinować z drukarką etykiet, addon generuje
gotową do druku stronę A4 z adresem ustawionym dokładnie tam, gdzie wypada okienko koperty —
wystarczy złożyć kartkę zgodnie z liniami składania.

---

## Powstanie projektu

Addon powstał jako prosty, lokalny dodatek do Home Assistant — bez żadnych zewnętrznych usług
i bez wysyłania danych adresowych poza własną sieć. Całość to mały serwer Flask z interfejsem
webowym, dostępny przez panel boczny HA (Ingress) oraz generujący czysty HTML do wydruku.

Projekt jest udostępniony w całości jako open source — możesz go zainstalować, zmodyfikować
i rozbudować zgodnie z własnymi potrzebami.

---

## Spis treści

1. [Instalacja](#instalacja)
2. [Jak to działa](#jak-to-działa)
3. [Dostęp do aplikacji](#dostęp-do-aplikacji)
4. [Edycja adresu](#edycja-adresu)
5. [Typy kopert](#typy-kopert)
6. [Dopasowanie pozycji](#dopasowanie-pozycji)
7. [Drukowanie](#drukowanie)
8. [Składanie kartki](#składanie-kartki)
9. [Rozwiązywanie problemów](#rozwiązywanie-problemów)
10. [Struktura plików](#struktura-plików)
11. [Wsparcie](#wsparcie)

---

## Instalacja

1. Skopiuj zawartość tego repozytorium do katalogu `/addons/koperta_druk/` na swoim
   Home Assistant (np. przez Samba, SSH/SCP, albo jako repozytorium dodatków HA).
2. W Home Assistant przejdź do **Ustawienia → Dodatki → Sklep z dodatkami**, odśwież listę
   lokalnych dodatków (przycisk ⋮ → "Sprawdź dostępność aktualizacji") — pojawi się dodatek
   **Koperta — Drukowanie Adresów**.
3. Zainstaluj i uruchom dodatek. Po starcie będzie dostępny w panelu bocznym HA pod nazwą
   **Koperta**.

> Dodatek zapisuje ustawienia (treść adresu, wybrany preset, przesunięcia) w `/data/settings.json`
> — to plik na trwałym wolumenie HA, więc dane przetrwają restart i aktualizacje dodatku.

---

## Jak to działa

```
Przeglądarka (HA panel boczny)
        │
        ▼
Flask (port 7099, Docker)
  - serwuje interfejs webowy
  - zapisuje ustawienia do /data/settings.json
  - generuje stronę druku (czysty HTML/CSS)
        │
        ▼
Przeglądarka (nowa karta)
  - wyświetla A4 z adresem i liniami składania
  - Ctrl+P → drukuj 1 stronę, marginesy: Brak
```

---

## Dostęp do aplikacji

| URL | Opis |
|-----|------|
| Panel boczny HA → **Koperta** | Przez HA Ingress (zalecane) |
| `http://<IP-TWOJEGO-HA>:7099` | Bezpośredni dostęp w sieci lokalnej |

---

## Edycja adresu

Pole adresu składa się z maksymalnie **dowolnej liczby linii** (domyślnie 5).

| Przycisk | Funkcja |
|----------|---------|
| **B** (przy każdej linii) | Włącza/wyłącza pogrubienie dla tej linii |
| **+ dodaj linię** | Dodaje nową pustą linię |
| **✕** (przy linii) | Usuwa linię |

Zmiany są **automatycznie zapisywane** po 0,8 sekundy (widoczny wskaźnik "✓ Zapisano" w nagłówku).

---

## Typy kopert

### 🇵🇱 Polska

| Preset | Opis | Pozycja na A4 |
|--------|------|---------------|
| **DL — okienko lewe dolne** | Standard PL, najpopularniejsza koperta biznesowa | góra: 148 mm, lewo: 20 mm |
| **DL — okienko lewe górne** | DL z okienkiem wyżej po lewej | góra: 105 mm, lewo: 20 mm |
| **DL — okienko prawe** | DL z okienkiem po prawej stronie | góra: 57 mm, lewo: 110 mm |
| **C5 — A4 złożony na pół** | Koperta C5, kartka składana raz | góra: 168 mm, lewo: 20 mm |
| **C4 — bez składania** | Duża koperta C4, A4 bez składania | góra: 40 mm, lewo: 20 mm |

### 🇩🇪 Niemcy / Deutschland

| Preset | Opis | Position auf A4 |
|--------|------|-----------------|
| **DIN lang — Normfenster (unten)** | Deutscher Standard DIN 680, häufigster Geschäftsbrief | oben: 148 mm, links: 20 mm |
| **DIN lang — Fenster links oben** | DIN lang mit Fenster im oberen Bereich | oben: 107 mm, links: 20 mm |
| **C5 — Halbformat** | Kuvert C5, A4 einmal gefaltet | oben: 163 mm, links: 20 mm |
| **C4 — Großbrief** | Großes Kuvert C4, A4 ungefaltet | oben: 40 mm, links: 20 mm |

> **Uwaga:** Jeśli adres nie trafia dokładnie w okienko, użyj suwaków dopasowania pozycji.

---

## Dopasowanie pozycji

Dwa suwaki pozwalają przesunąć adres o ±30 mm względem wybranego presetu:

- **Przesunięcie w lewo/prawo** — oś X
- **Przesunięcie góra/dół** — oś Y

Podgląd A4 aktualizuje się na żywo. Po wybraniu nowego presetu suwaki resetują się do zera.

---

## Drukowanie

1. Kliknij przycisk **🖨 Drukuj** w prawym górnym rogu
2. Otworzy się nowa karta z podglądem A4
3. Naciśnij **Ctrl+P** (lub przycisk "Drukuj" na niebieskim pasku)
4. W oknie drukowania ustaw **Marginesy: Brak (None)**
5. Upewnij się że format to **A4**, orientacja **Pionowa**
6. Drukuj

> Linie składania i niebieska ramka okienka są widoczne na ekranie jako pomoc wizualna.  
> Ramka okienka drukuje się jako cienka niebieska linia — możesz ją zignorować, jest bardzo delikatna.

---

## Składanie kartki

### DL / DIN lang (3 części)

```
┌─────────────────────┐  ← góra kartki (0 mm)
│                     │
│   część górna       │
│                     │
├ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┤  ← złóż tutaj (99 mm)
│                     │
│   część środkowa    │  ← ta część wychodzi z koperty
│   [ADRES TUTAJ]     │     przez okienko
│                     │
├ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┤  ← złóż tutaj (198 mm)
│                     │
│   część dolna       │
│                     │
└─────────────────────┘  ← dół kartki (297 mm)

Składanie: dolna część do góry → górna część na wierzch
Włóż do koperty stroną z adresem do przodu
```

### C5 (1 złożenie)

```
┌─────────────────────┐
│   górna połowa      │
│                     │
├ ─ ─ ─ ─ ─ ─ ─ ─ ─ ┤  ← złóż tutaj (148,5 mm)
│                     │
│   dolna połowa      │  ← ta strona wychodzi przez okienko
│   [ADRES TUTAJ]     │
└─────────────────────┘

Składanie: górna połowa do tyłu
```

---

## Rozwiązywanie problemów

**Adres nie trafia w okienko**  
→ Użyj suwaków "Dopasowanie pozycji" (±30 mm w każdą stronę)

**Drukuje się 2 kartki (druga pusta)**  
→ Sprawdź marginesy w oknie drukowania — muszą być ustawione na **Brak (None)**

**Strona druku pokazuje 404**  
→ Korzystaj z aplikacji przez panel HA (Ingress), nie wchodź bezpośrednio na port 7099 dla drukowania

**Ustawienia się nie zapisują**  
→ Sprawdź czy addon ma uprawnienia do zapisu w `/data` (domyślnie tak, jeśli zainstalowany przez HA)

**Aplikacja nie odpowiada**  
→ W HA: Ustawienia → Dodatki → Koperta → Uruchom ponownie

---

## Struktura plików

```
.
├── config.yaml                  ← konfiguracja addona HA
├── Dockerfile                   ← obraz Docker (python:3.12-slim)
├── requirements.txt             ← Flask
├── README.md                    ← ta dokumentacja
└── app/
    ├── app.py                   ← Flask backend (port 7099)
    └── templates/
        ├── index.html           ← interfejs (edycja, presety, podgląd)
        └── print.html           ← strona druku (czyste Jinja2)
```

Po instalacji w Home Assistant cała ta zawartość trafia do `/addons/koperta_druk/`.
Dodatkowo dodatek korzysta z trwałego wolumenu `/data/` (montowanego automatycznie przez HA),
gdzie zapisuje plik `settings.json` z aktualnym adresem i ustawieniami — ten plik nie jest
częścią repozytorium.

---

## Wsparcie

Jeśli ten projekt okazał się przydatny, możesz postawić mi kawę :)

[![Buy Me A Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-FFDD00?style=for-the-badge&logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/Willovex)
