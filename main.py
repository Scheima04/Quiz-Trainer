"""Startpunkt des Quiz-Trainers.

Startet das Hauptmenü. Von dort aus wählt der Nutzer, ob er ein Quiz
starten, eine Kategorie oder Frage hinzufügen, ein Quiz löschen oder
das Programm beenden möchte.
"""
from quiz.Interface.userInterface import hauptmenue


def main():
    """Startet das Programm mit dem Hauptmenü."""
    # Strg+C oder Strg+D beendet das Programm ohne Fehlermeldung.
    try:
        hauptmenue()
    except (KeyboardInterrupt, EOFError):
        print("\nAuf Wiedersehen!")


# Nur ausführen, wenn main.py direkt gestartet wird (python main.py).
if __name__ == "__main__":
    main()
