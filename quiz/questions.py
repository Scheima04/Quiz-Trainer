# US 9 – Fragen aus CSV laden


def load_questions():
    """Lädt Fragen aus der CSV-Datei und prüft die Spaltenanzahl."""
    questions = []  # Leere Liste erstellen

    try:
        # CSV-Datei öffnen
        with open("quiz/quiz_9_fragen.csv", "r",
                  encoding="utf-8-sig") as file:

            # Spaltennamen lesen
            header = file.readline().strip().split(";")

            # Jede Frage lesen
            for line in file:
                # Leere Zeilen überspringen
                if line.strip() == "":
                    continue

                values = line.strip().split(";")  # Werte trennen

                # Anzahl der Spalten prüfen
                if len(values) == len(header):
                    question = {}  # Leeres Dictionary

                    # Spaltennamen und Werte verbinden
                    for i in range(len(header)):
                        question[header[i]] = values[i]

                    # Frage zur Liste hinzufügen
                    questions.append(question)

                else:
                    print(f"Zeile mit ID {values[0]} ist fehlerhaft "
                          "und wird übersprungen.")

    # Fehler behandeln, falls Datei fehlt
    except FileNotFoundError:
        print("Fehler: CSV-Datei nicht gefunden.")

    return questions  # Alle Fragen zurückgeben
