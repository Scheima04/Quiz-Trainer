"""Startpunkt des Quiz-Trainers.

Startet das Hauptmenü. Von dort aus wählt der Nutzer, ob er ein Quiz
starten, eine Kategorie oder Frage hinzufügen, ein Quiz löschen oder
das Programm beenden möchte.
"""
from quiz.Interface.userInterface import hauptmenue


def main():
    """Startet das Programm mit dem Hauptmenü."""
    hauptmenue()


# Nur ausführen, wenn main.py direkt gestartet wird (python main.py).
if __name__ == "__main__":
    main()
    