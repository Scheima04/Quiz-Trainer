# US1: Hauptmenü des Quiz-Trainers


from quiz.ask import run_quiz
from quiz.manage import kategorie_auswaehlen, add_category, add_question
from quiz.questions import load_questions
from quiz.delete import delete_quiz


def hauptmenue():
    """Zeigt das Hauptmenü und verarbeitet die Nutzereingaben."""
    auswahl = ""

    # Das Menü wird wiederholt, bis der Nutzer 5 eingibt.
    while auswahl != "5":
        print("HAUPTMENÜ")
        print("1. Quiz starten")
        print("2. Kategorie hinzufügen")
        print("3. Frage hinzufügen")
        print("4. Quiz löschen")
        print("5. Programm beenden")

        auswahl = input("Bitte wähle eine Option: ")
        # Fragen aus CSV laden
        questions = load_questions()

        if auswahl == "1":
            # Kategorie auswählen
            kategorie = kategorie_auswaehlen(questions)
            # Quiz nur starten, wenn eine Kategore ausgewählt wurde
            if kategorie is not None:
                run_quiz(questions, kategorie)

        elif auswahl == "2":
            print("Kategorie hinzufügen")
            add_category(questions)

        elif auswahl == "3":
            print("Frage hinzufügen")
            add_question(questions)

        elif auswahl == "4":
            print("Quiz löschen")
            delete_quiz(questions)

        # Dieser Teil gehört auch zur User Story 12: Programm beenden
        elif auswahl == "5":
            print("Auf Wiedersehen!")

        else:
            print("Ungültige Eingabe")
