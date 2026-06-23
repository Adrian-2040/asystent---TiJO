# Generator Testów Jednostkowych

Aplikacja AI która generuje testy jednostkowe dla wklejonego kodu.

## Jak uruchomić

**Krok 1** - zainstaluj biblioteki:
```
pip install -r requirements.txt
```

**Krok 2** - ustaw klucz API Gemini (pobierz z https://aistudio.google.com/apikey):
```
$env:GEMINI_API_KEY="twój_klucz_tutaj"
```

**Krok 3** - uruchom aplikację:
```
python app.py
```

**Krok 4** - otwórz przeglądarkę: http://localhost:5000

## Pliki projektu

- `app.py` - serwer Flask + połączenie z Gemini API (Python)
- `templates/index.html` - strona HTML
- `static/style.css` - wygląd strony
- `static/app.js` - obsługa kliknięć (JavaScript)
- `requirements.txt` - lista bibliotek do zainstalowania
