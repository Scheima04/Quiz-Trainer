# Gemeinsame Hilfsfunktionen für User Story 10 und 11
# (ask_text, ask_choice, get_existing_categories, create_question,
# save_to_csv)


def ask_text(prompt):
    """Fragt einen Text ab und prüft, ob die Eingabe gültig ist."""
    while True:
        # Verhindert Leerzeichen am Anfang und Ende.
        text = input(prompt).strip()

        # Semikolons sind nicht erlaubt, da sie in der CSV-Datei
        # als Trennzeichen verwendet werden.
        if text == "" or ";" in text:
            print("Ungültige Eingabe. Bitte geben Sie einen gültigen "
                  "Text ein. (Die Eingabe darf nicht leer sein "
                  "und kein Semikolon (;) enthalten.)")
        else:
            return text


def ask_choice(prompt, choices):
    """Prüft die Nutzereingabe und gibt den entsprechenden Wert zurück."""
    while True:
        answer = input(prompt).strip()

        if answer not in choices:
            print("Ungültige Eingabe. Bitte wählen Sie eine der "
                  "angegebenen Nummern und versuchen Sie es erneut.")
        else:
            return choices[answer]


def get_existing_categories(question_list):
    """Sammelt alle vorhandenen Kategorien, ohne sie
    doppelt aufzulisten."""
    categories = []

    for question in question_list:
        if question["category"] not in categories:
            categories.append(question["category"])

    return categories


def create_question(question_list, category):
    """Erstellt eine neue Quizfrage mit Fragetyp, Antworten, Lösung
    und eigener ID."""
    question_type = ask_choice(
        "Welchen Fragetyp möchten Sie wählen?\n"
        "1. Multiple Choice\n"
        "2. True/False\n"
        "Bitte geben Sie die entsprechende Nummer ein: ",
        {"1": "Multiple Choice", "2": "True/False"})

    question_text = ask_text("Wie lautet Ihre neue Quizfrage?: ")

    if question_type == "Multiple Choice":
        options = [ask_text("Antwort 1: "), ask_text("Antwort 2: "),
                   ask_text("Antwort 3: ")]
        letters = {"1": "a", "2": "b", "3": "c"}
    else:
        # Dritte Antwort bleibt leer, wegen der CSV-Struktur.
        options = ["WAHR", "FALSCH", ""]
        letters = {"1": "a", "2": "b"}

    solution = ask_choice("Welche Antwort ist richtig? Geben Sie die "
                          "entsprechende Nummer ein: ", letters)

    # Ermittelt die nächste ID, damit jede neue Frage eine eigene
    # Nummer erhält.
    highest_id = 0

    for question in question_list:
        question_id_number = int(question["ID"])

        if question_id_number > highest_id:
            highest_id = question_id_number

    new_id = highest_id + 1

    return {
        "ID": str(new_id),
        "category": category,
        "type": question_type,
        "question": question_text,
        "option_a": options[0],
        "option_b": options[1],
        "option_c": options[2],
        "solution": solution}


def save_to_csv(question):
    """Speichert die neu hinzugefügte Quizfrage in der CSV-Datei."""
    with open("quiz/quiz_9_fragen.csv", "a", encoding="utf-8") as outfile:
        outfile.write(
            question["ID"] + ";" +
            question["category"] + ";" +
            question["type"] + ";" +
            question["question"] + ";" +
            question["option_a"] + ";" +
            question["option_b"] + ";" +
            question["option_c"] + ";" +
            question["solution"] + "\n"
        )


# User Story 10: Neue Kategorie hinzufügen
def add_category(question_list):
    """Erstellt eine neue Kategorie mit einer ersten Quizfrage."""
    existing = get_existing_categories(question_list)

    # Die Vergleichsliste existing_lower verhindert doppelte Kategorienamen
    # unabhängig von Grossschreibung und Leerzeichen, ohne die ursprünglichen
    # Kategorienamen zu verändern.
    existing_lower = []

    for category in existing:
        existing_lower.append(category.strip().lower())

    while True:
        category_name = ask_text("Wie soll die neue Kategorie heissen?: ")

        if category_name.lower() not in existing_lower:
            break
        else:
            print("Ungültige Eingabe. "
                  "Der Kategoriename ist leider nicht "
                  "gültig oder bereits vergeben. "
                  "Bitte wählen Sie einen anderen Namen.")

    print("Erstellen Sie die erste Frage für Ihre neue Kategorie.")

    # Exception Handling
    try:
        new_question = create_question(question_list, category_name)
        save_to_csv(new_question)

    # Verhindert einen Programmabsturz bei ungültigen vorhandenen IDs.
    except ValueError:
        print("Bei der Erstellung der neuen Kategorie ist ein Fehler"
              " aufgetreten. Die Kategorie wurde nicht hinzugefügt.")
        return

    # Verhindert einen Programmabsturz bei Problemen mit der CSV-Datei.
    except OSError:
        print("Beim Speichern der neuen Kategorie ist ein Fehler "
              "aufgetreten. Die Kategorie wurde nicht hinzugefügt.")
        return

    question_list.append(new_question)
    print("Die neue Kategorie wurde erfolgreich hinzugefügt.")


# User Story 11: Neue Frage hinzufügen.
def add_question(question_list):
    """Fügt einer vorhandenen Kategorie neue Quizfragen hinzu."""
    categories = get_existing_categories(question_list)

    if categories == []:
        print("Es ist noch keine Kategorie vorhanden. "
              "Bitte fügen Sie zuerst eine Kategorie hinzu.")
        return

    choices = {}

    # Hier wird mit den Nummern die Auswahl, ohne erneutes
    # Eintippen des Kategorienamens, ermöglicht.
    for i in range(len(categories)):
        # i + 1, damit die Nummerierung bei 1 beginnt statt bei 0.
        print(f"{i + 1}. {categories[i]}")
        # Fügt dem choices-Dictionary die Nummer als Schlüssel
        # und den Kategorienamen als Wert hinzu.
        choices[str(i + 1)] = categories[i]

    category = ask_choice(
        "Welche Kategorie soll die neue Frage erhalten?: ", choices)

    # Ermöglichtmehrere Fragen in der gleichen Kategorie hinzuzufügen,
    # ohne dass der Nutzer die Kategorie jedes Mal erneut auswählen muss.
    while True:
        # Exception Handling
        try:
            new_question = create_question(question_list, category)
            save_to_csv(new_question)

        # Verhindert einen Programmabsturz bei ungültigen vorhandenen IDs.
        except ValueError:
            print("Bei der Erstellung der neuen Frage ist ein Fehler "
                  "aufgetreten. Die Frage wurde nicht hinzugefügt.")
            return

        # Fängt Fehler beim Öffnen oder Schreiben der CSV-Datei ab.
        except OSError:
            print("Beim Speichern der neuen Frage ist ein Fehler "
                  "aufgetreten. Die Frage wurde nicht hinzugefügt.")
            return

        question_list.append(new_question)
        print("Die neue Frage wurde erfolgreich hinzugefügt "
              "und gespeichert.")

        add_another_question = ask_choice(
            "Möchten Sie eine weitere Frage in dieser Kategorie hinzufügen?\n"
            "1. Ja\n"
            "2. Nein\n"
            "Ihre Auswahl: ", {"1": "Ja", "2": "Nein"})

        if add_another_question == "Nein":
            break


# US2: Kategorie auswählen
def kategorie_auswaehlen(quizzes):
    """Zeigt Kategorien an und gibt die ausgewählte Kategorie zurück."""

    # Vorhandene Kategorien ohne Duplikate sammeln
    kategorien = get_existing_categories(quizzes)

    # Prüfen, ob Kategorien vorhanden sind
    if kategorien == []:
        print("Keine Kategorien vorhanden.")
        return None

    # Kategorien anzeigen und gültige Nummern sammeln
    nummern = []
    nummer = 1
    for kategorie in kategorien:
        print(nummer, kategorie)
        nummern.append(str(nummer))
        nummer = nummer + 1

    # Kategorie auswählen
    auswahl = input("Wähle eine Kategorienummer: ")

    # Ungültige Eingaben erneut abfragen
    while auswahl not in nummern:
        print("Ungültige Kategorienummer")
        auswahl = input("Wähle eine Kategorienummer: ")

    # Ausgewählte Kategorie zurückgeben
    return kategorien[int(auswahl) - 1]
