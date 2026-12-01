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
            print("-> Neues Ticket erstellen")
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