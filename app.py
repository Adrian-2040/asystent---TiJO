# =============================================================
# app.py - GŁÓWNY PLIK APLIKACJI
# =============================================================
# Używamy biblioteki Flask - mini serwer w Pythonie.
# Dzięki niemu nasza aplikacja działa jak strona internetowa
# na naszym komputerze pod adresem: http://localhost:5000
# =============================================================

# Importujemy potrzebne biblioteki
import os                        # os - do odczytania klucza API ze zmiennych systemowych
from google import genai         # nowa biblioteka Google do komunikacji z Gemini AI
from flask import Flask, render_template, request, jsonify
# Flask          - klasa, która tworzy naszą aplikację webową
# render_template - funkcja, która wyświetla plik HTML użytkownikowi
# request        - odczytuje dane przesłane przez przeglądarkę (np. kod użytkownika)
# jsonify        - funkcja, która zamienia dane Pythona na format JSON zrozumiały dla JavaScript

# =============================================================
# TWORZYMY APLIKACJĘ FLASK
# =============================================================
# Flask - KLASA, czyli szablon na aplikację webową
# app to nasz obiekt aplikacji - jak "pudełko" które trzyma całą aplikację.
# # OBIEKT - konkretna rzecz stworzona według szablonu (klasy)
# __name__ specjalna zmienna, która mówi Flaskowi gdzie szukać plików HTML i CSS.
#
# KONSTRUKTOR - specjalna metoda __init__ w klasie,
# która uruchamia się automatycznie przy tworzeniu obiektu.
# Gdy piszemy Flask(__name__), Python wywołuje konstruktor
# klasy Flask, który przygotowuje nasz serwer do działania.
# =============================================================
app = Flask(__name__)

# =============================================================
# KLUCZ API - hasło do Gemini AI
# =============================================================
# Klucz API pobieramy ze zmiennej środowiskowej GEMINI_API_KEY.
# Zmienną ustawiamy w terminalu przed uruchomieniem:
#   $env:GEMINI_API_KEY="twój_klucz"  (Windows PowerShell)
# os.environ.get() odczytuje tę zmienną - jeśli nie istnieje, zwraca pusty string "".
API_KEY = os.environ.get("GEMINI_API_KEY", "")

# =============================================================
# PROMPT - instrukcja dla AI
# =============================================================
# Prompt to tekst który mówi AI kim jest i jak ma się zachowywać.
# Dzięki temu AI wie że ma generować testy jednostkowe.
PROMPT_AGENTA = """Jesteś ekspertem od testowania oprogramowania z wieloletnim doświadczeniem.
Twoje zadanie to generowanie testów jednostkowych dla kodu który otrzymujesz.
Generujesz testy w odpowiednim frameworku (pytest dla Pythona, JUnit dla Javy, Jest dla JavaScript).
Odpowiadasz precyzyjnie i profesjonalnie.
Zawsze formatujesz kod w blokach ```język ... ```.
Odpowiadasz po polsku, kod piszesz po angielsku."""

# =============================================================
# TRASA "/" - strona główna
# =============================================================
# Dekorator @app.route("/")
# To specjalna funkcja która "opakowuje" naszą funkcję i dodaje
# jej nowe możliwości - tutaj przypisuje adres URL "/" do funkcji.
# mówi Flaskowi:
# "Gdy ktoś wejdzie na adres http://localhost:5000, uruchom tę funkcję"
@app.route("/")
def strona_glowna():
    # Sprawdzamy czy klucz API jest ustawiony - przekazujemy tę info do HTML
    jest_klucz = bool(API_KEY)
    # render_template wyświetla plik index.html z folderu templates/
    return render_template("index.html", jest_klucz=jest_klucz)


# =============================================================
# TRASA "/generuj" - generowanie testów | FUNKCJA obsługująca żądanie HTTP POST
# =============================================================
# REST API - nasz Flask udostępnia "endpoint" pod adresem /generuj
# HTTP POST - metoda wysyłania danych do serwera (np. kod użytkownika)
# HTTP GET  - metoda pobierania danych z serwera (np. strona główna)
# JSON - format wymiany danych między JavaScript a Python
#        wygląda jak słownik: {"klucz": "wartość"}
# methods=["POST"] oznacza że ta funkcja przyjmuje dane wysłane z formularza.
# Uruchamia się gdy JavaScript wysyła kod użytkownika do analizy.
@app.route("/generuj", methods=["POST"])
def generuj_testy():

    # Sprawdzamy czy klucz API jest ustawiony
    if not API_KEY:
        return jsonify({"error": "Brak klucza API! Ustaw GEMINI_API_KEY i uruchom ponownie."}), 400

    # request.get_json() odczytuje dane przesłane przez JavaScript (format JSON)
    dane = request.get_json()
    kod = dane.get("kod", "").strip()  # pobieramy kod, strip() usuwa zbędne spacje

    # Jeśli użytkownik nic nie wpisał, zwracamy błąd
    if not kod:
        return jsonify({"error": "Wklej kod do pola tekstowego!"}), 400

    # Budujemy zapytanie do AI - łączymy prompt agenta z kodem użytkownika
    zapytanie = f"{PROMPT_AGENTA}\n\nWygeneruj testy jednostkowe dla poniższego kodu:\n\n```\n{kod}\n```"

    # =============================================================
    # PRZECHWYTYWANIE WYJĄTKÓW - try/except
    # =============================================================
    try:
        # Tworzymy klienta Gemini API - nowy sposób z dokumentacji
        klient = genai.Client(api_key=API_KEY)

        # Wysyłamy zapytanie do Gemini i czekamy na odpowiedź
        # generate_content() wysyła wiadomość i zwraca odpowiedź AI
        odpowiedz = klient.models.generate_content(
            model="gemini-2.5-flash",
            contents=zapytanie
        )

        # Zwracamy odpowiedź AI do przeglądarki w formacie JSON
        return jsonify({"wynik": odpowiedz.text})

    except Exception as blad:
        # Exception łapie każdy błąd który może się zdarzyć
        # np. brak internetu, zły klucz API, przekroczony limit
        return jsonify({"error": f"Błąd Gemini API: {str(blad)}"}), 500


# =============================================================
# URUCHOMIENIE SERWERA
# =============================================================
# Ten blok uruchamia się tylko gdy piszemy: python app.py
# debug=True - pokazuje błędy i automatycznie restartuje po zmianach w kodzie
if __name__ == "__main__":
    print("Aplikacja działa! Wejdź na: http://localhost:5000")
    if not API_KEY:
        print("UWAGA: Brak klucza GEMINI_API_KEY!")
    app.run(debug=True, port=5000)
