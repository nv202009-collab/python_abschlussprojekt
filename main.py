from pathlib import Path


def eingabe_nicht_leer(prompt):
    while True:
        wert = input(prompt).strip()
        if wert:
            return wert
        print("Eingabe darf nicht leer sein. Bitte erneut eingeben.")


def neues_ticket_erstellen():
    print("\n--- Neues Ticket erstellen ---")
    name = eingabe_nicht_leer("Name: ")
    abteilung = eingabe_nicht_leer("Abteilung: ")
    problem = eingabe_nicht_leer("Problem: ")
    prioritaet = eingabe_nicht_leer("Priorität (z. B. niedrig, mittel, hoch): ")
    status = eingabe_nicht_leer("Status (z. B. offen, in Bearbeitung): ")

    try:
        Path("tickets").mkdir(exist_ok=True)
        with open("tickets/neue_tickets.txt", "a", encoding="utf-8") as file:
            file.write(f"Name: {name}\n")
            file.write(f"Abteilung: {abteilung}\n")
            file.write(f"Problem: {problem}\n")
            file.write(f"Priorität: {prioritaet}\n")
            file.write(f"Status: {status}\n")
            file.write("-" * 30 + "\n")
        print("Ticket wurde erfolgreich in tickets/neue_tickets.txt gespeichert!")
    except OSError as e:
        print(f"Fehler beim Speichern des Tickets: {e}")


def zeige_menue():
    print("\n=== IT-Support und Systemadmin Diagnose-Tool ===")
    print("1 Neues Ticket erstellen")
    print("2 Bestehende Tickets anzeigen")
    print("3 Benutzerliste anzeigen")
    print("4 Inventarliste anzeigen")
    print("5 Logdatei durchsuchen")
    print("6 Ordner analysieren")
    print("7 Systemreport erstellen")
    print("8 Programm beenden")


def main():
    while True:
        zeige_menue()
        auswahl = input("Auswahl eingeben: ").strip()

        if auswahl == "1":
            neues_ticket_erstellen()
        elif auswahl == "2":
            print("-> Bestehende Tickets anzeigen")
        elif auswahl == "3":
            print("-> Benutzerliste anzeigen")
        elif auswahl == "4":
            print("-> Inventarliste anzeigen")
        elif auswahl == "5":
            print("-> Logdatei durchsuchen")
        elif auswahl == "6":
            print("-> Ordner analysieren")
        elif auswahl == "7":
            print("-> Systemreport erstellen")
        elif auswahl == "8":
            print("Programm wird beendet.")
            break
        else:
            print("Ungültige Auswahl! Bitte eine Zahl von 1 bis 8 eingeben.")


if __name__ == "__main__":
    main()