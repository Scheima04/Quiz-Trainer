# US7 - Ergebnis anzeigen
from quiz.result import show_result


# US3: Multiple-Choice-Fragen
# Zeigt Fragen mit drei Antwortmöglichkeiten und prüft die Antwort.
def multiple_choice(question):
    """Zeigt eine Multiple-Choice-Frage an und prüft die Antwort."""
    print(question["question"])
    print("1.", question["option_a"])
    print("2.", question["option_b"])
    print("3.", question["option_c"])
    # Bei einer ungültigen Eingabe wird erneut nach einer Antwort gefragt.
    answer = input("Deine Antwort (1, 2 oder 3): ").strip()

    while answer != "1" and answer != "2" and answer != "3":
        print("Ungültige Eingabe")
        answer = input("Deine Antwort (1, 2 oder 3): ").strip()

    if answer == "1":
        selected_answer = "a"
    elif answer == "2":
        selected_answer = "b"
    else:
        selected_answer = "c"
    # Vergleicht die Antwort mit der Lösung und gibt True oder False zurück.
    return selected_answer == question["solution"]


# US 4 - Wahr/Falsch-Fragen
# Parameter question: eine Frage aus der CSV als Dictionary.
def ask_true_false(question):
    """Stellt eine Wahr/Falsch-Frage und prüft die Antwort.

    Gibt True zurück, wenn die Antwort richtig ist, sonst False.
    """
    # Übersetzt die Eingabe 1/2 in die Lösung a/b aus der CSV.
    choices = {"1": "a", "2": "b"}

    # Wiederholen, bis 1 oder 2 eingegeben wird.
    while True:
        # "question" = Spalte mit dem Fragetext
        # question = diese Frage (CSV-Zeile)
        print(question["question"])
        print("1. Wahr")
        print("2. Falsch")
        answer = input("Deine Antwort (1 oder 2): ").strip()

        if answer in choices:
            break

        print("Ungültige Eingabe")

    # Nach dem break (gültige Eingabe): 1/2 -> a/b, mit Lösung aus CSV
    # vergleichen und True/False an run_quiz zurückgeben.
    return choices[answer] == question["solution"]


# US 5 - Feedback nach jeder Antwort
def show_feedback(is_correct, question):
    """Zeigt an, ob die Antwort richtig war, sonst die Lösung."""
    # is_correct: True/False von ask_true_false/multiple_choice, via run_quiz.
    if is_correct:
        print("Richtig!")
    else:
        # Schlüssel zusammenbauen, z.B. "option_" + "a" = "option_a".
        correct_answer = question["option_" + question["solution"]]

        # In der CSV steht WAHR/FALSCH, angezeigt wird Wahr/Falsch.
        if question["type"] == "True/False":
            correct_answer = correct_answer.capitalize()

        print(f"Falsch! Die richtige Antwort ist: {correct_answer}")


# US 6 - Fehlerhafte Fragen erkennen
# Prüft, ob die Lösung gültig ist
# Gibt True zurück, wenn ja, sonst False.
def has_valid_solution(question):
    """Prüft, ob die Lösung zum Fragetyp passt (a-c bzw. a-b)."""
    if question["type"] == "True/False":
        return question["solution"] in ["a", "b"]
    return question["solution"] in ["a", "b", "c"]


# US 6 - Nur die Fragen der gewählten Kategorie
def get_category_questions(questions, category):
    """Gibt alle Fragen zurück, die zur Kategorie gehören."""
    # List Comprehension: Nimm jede Frage aus questions,
    # aber nur wenn ihre Kategorie die gewählte ist,
    # und pack sie in eine neue Liste.
    return [question for question in questions
            if question["category"] == category]


# US 6 - Alle Fragen einer Kategorie nacheinander
def run_quiz(questions, category):
    """Stellt alle Fragen einer Kategorie und zählt richtige Antworten.

    Fehlerhafte Fragen werden übersprungen und nicht gezählt.
    """
    correct = 0
    asked = 0

    for question in get_category_questions(questions, category):
        # Alles im try, damit auch ein fehlender Schlüssel abgefangen wird.
        try:
            # "A" oder " a " in der CSV soll auch als "a" gelten.
            question["solution"] = question["solution"].strip().lower()

            # Vorher prüfen, damit eine kaputte Frage gar nicht gestellt wird.
            if not has_valid_solution(question):
                print("Diese Frage ist fehlerhaft und wird übersprungen.")
                continue

            # Ergebnis True/False in is_correct, dann an show_feedback.
            if question["type"] == "True/False":
                is_correct = ask_true_false(question)
            else:
                is_correct = multiple_choice(question)
            show_feedback(is_correct, question)
        # Fehlt in der Frage aus der CSV ein Schlüssel (z.B. "solution"),
        # wird diese Frage übersprungen statt abzustürzen.
        except KeyError:
            print("Diese Frage ist fehlerhaft und wird übersprungen.")
        # else: nur wenn kein Fehler kam -> Frage zählt.
        else:
            asked += 1
            if is_correct:
                correct += 1

    # US 7 - Zeigt Ergebnis an.
    show_result(correct, asked)
    return correct, asked
