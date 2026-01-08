# Quiz App - Google Forms Clone

Aplikacja Django typu "Google Forms" do tworzenia i rozwiązywania quizów.

## Jak uruchomić?

1. Upewnij się, że masz zainstalowane zależności w `.venv`.
2. Uruchom skrypt startowy:
   ```bash
   chmod +x startapp.sh
   ./startapp.sh
   ```
   *Lub bezpośrednio:*
   ```bash
   python manage.py runserver
   ```

## Szybki dostęp

- **Quiz z WOS i Historii:** [http://127.0.0.1:8000/quiz/2/](http://127.0.0.1:8000/quiz/2/)
- **Panel Administratora:** [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Dane logowania (Admin)

- **Login:** `admin`
- **Hasło:** `admin`

## Funkcjonalności

- Administrator może tworzyć quizy w panelu admina.
- Obsługa pytań otwartych (Text Input) oraz zamkniętych (ABCD).
- Automatyczne zapisywanie odpowiedzi (Submissions).
- Możliwość dodawania wyjaśnień do pytań.
