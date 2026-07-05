# 🚀 NASA Explorer

Prosta aplikacja desktopowa napisana w Pythonie, wykorzystująca **NASA Astronomy Picture of the Day (APOD) API**. Program umożliwia pobieranie i wyświetlanie zdjęć astronomicznych wraz z opisem oraz zapis wybranego zdjęcia na dysku.

## 📷 Funkcje

- Pobieranie **dzisiejszego zdjęcia NASA**
- Pobieranie zdjęcia z **wybranego dnia**
- Losowanie zdjęcia z archiwum NASA
- Wyświetlanie:
  - tytułu
  - daty
  - opisu zdjęcia
  - fotografii
- Zapisywanie zdjęcia do folderu `images`
- Obsługa błędów przy połączeniu z API

---

## 🛠 Technologie

- Python 3
- Tkinter
- Requests
- Pillow
- NASA APOD API

---

## 📂 Struktura projektu

```
nasa-api/
│
├── main.py          # Uruchamianie aplikacji
├── gui.py           # Interfejs graficzny
├── nasa_api.py      # Komunikacja z NASA API
├── downloader.py    # Pobieranie i zapisywanie zdjęć
├── config.py        # Konfiguracja API
├── images/          # Folder zapisanych zdjęć
└── README.md
```

---

## ⚙️ Instalacja

### 1. Sklonuj repozytorium

```bash
git clone https://github.com/TWOJ_LOGIN/nasa-explorer.git
```

### 2. Przejdź do folderu projektu

```bash
cd nasa-explorer
```

### 3. Utwórz środowisko wirtualne

Windows:

```bash
py -m venv .venv
```

Aktywacja:

```bash
.venv\Scripts\activate
```

### 4. Zainstaluj wymagane biblioteki

```bash
pip install requests pillow
```

---

## ▶️ Uruchomienie

```bash
python main.py
```

---

## 🔑 Klucz API

Projekt domyślnie korzysta z klucza testowego NASA:

```python
API_KEY = "DEMO_KEY"
```

Można również wygenerować własny darmowy klucz na stronie:

https://api.nasa.gov/

Po otrzymaniu klucza wystarczy zmienić wartość w pliku `config.py`:

```python
API_KEY = "TWÓJ_KLUCZ_API"
```

---

## 🌌 Wykorzystywane API

NASA Astronomy Picture of the Day (APOD)

Endpoint:

```
https://api.nasa.gov/planetary/apod
```

Przykładowe zapytanie:

```
https://api.nasa.gov/planetary/apod?api_key=DEMO_KEY
```

---

## 📸 Przykładowe działanie

1. Uruchom aplikację.
2. Wpisz datę w formacie `YYYY-MM-DD` lub pozostaw pole puste.
3. Kliknij **Wyświetl**.
4. Aplikacja pobierze dane z NASA API.
5. Wyświetli zdjęcie oraz jego opis.
6. Kliknij **Zapisz zdjęcie**, aby pobrać obraz do folderu `images`.

---

## 👨‍💻 Autor

Krystian Kęsek

Projekt wykonany w ramach nauki języka Python oraz wykorzystania zewnętrznych API REST.