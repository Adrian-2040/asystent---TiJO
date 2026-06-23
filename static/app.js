// =============================================================
// app.js - LOGIKA STRONY (JavaScript)
// =============================================================
// Co tu robimy:
// 1. Pobieramy kod wpisany przez użytkownika
// 2. Wysyłamy go do naszego serwera Flask (Python)
// 3. Flask wysyła kod do Gemini AI
// 4. Dostajemy odpowiedź i pokazujemy ją na stronie
// =============================================================

// Funkcja uruchamia się po kliknięciu przycisku "Generuj testy"
// onclick="generujTesty()" w HTML wywołuje tę funkcję
async function generujTesty() {

    // Pobieramy referencje do elementów HTML przez ich id=""
    const pole = document.getElementById("kod");        // pole tekstowe z kodem
    const przycisk = document.getElementById("przycisk"); // przycisk
    const wyniki = document.getElementById("wyniki");   // div z wynikami

    // Pobieramy tekst wpisany przez użytkownika i usuwamy zbędne spacje
    const kod = pole.value.trim();

    // Sprawdzamy czy użytkownik wpisał jakiś kod
    if (!kod) {
        alert("Wklej najpierw kod do pola tekstowego!");
        return; // przerywamy funkcję - return kończy wykonanie
    }

    // Blokujemy przycisk żeby nie kliknąć dwa razy podczas ładowania
    przycisk.disabled = true;
    przycisk.textContent = "Generuję... ⏳";

    // Ukrywamy poprzednie wyniki jeśli były
    wyniki.className = "ukryty";
    wyniki.textContent = "";

    try {
        // =============================================================
        // fetch() - wysyłamy dane do serwera Flask
        // =============================================================
        // "/generuj" - to adres w naszym Flask (patrz app.py @app.route("/generuj"))
        // method: "POST" - wysyłamy dane (nie tylko pobieramy stronę)
        // body: JSON.stringify({kod: kod}) - zamieniamy dane na format JSON
        const odpowiedz = await fetch("/generuj", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ kod: kod })
        });

        // Zamieniamy odpowiedź serwera na obiekt JavaScript
        const dane = await odpowiedz.json();

        // Sprawdzamy czy serwer zwrócił błąd
        if (dane.error) {
            wyniki.className = "blad";
            wyniki.textContent = "Błąd: " + dane.error;
        } else {
            // Sukces! Pokazujemy wygenerowane testy
            wyniki.className = ""; // usuwamy klasę "ukryty"
            wyniki.textContent = dane.wynik;
        }

    } catch (err) {
        // catch łapie błędy np. brak połączenia z serwerem
        wyniki.className = "blad";
        wyniki.textContent = "Błąd połączenia z serwerem: " + err.message;
    }

    // Odblokowujemy przycisk po zakończeniu
    przycisk.disabled = false;
    przycisk.textContent = "Generuj testy ▶";
}
