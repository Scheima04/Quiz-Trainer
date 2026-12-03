# User Story 7 – Ergebnis anzeigen

def show_result(correct, total):
    """Zeigt die richtigen Antworten und den Prozentwert an."""
    
    # Prozentwert berechnen, wenn Fragen vorhanden sind
    if total > 0:   
        percentage = correct / total * 100 
    else:
        percentage = 0                                 

    # Ergebnis im Terminal anzeigen
    print("===== QUIZ ERGEBNIS =====")
    print(f"Richtige Antworten: {correct} von {total}")
    print(f"Ergebnis: {percentage:.2f} %")