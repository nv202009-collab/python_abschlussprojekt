import csv
import csv
from datetime import datetime
from pathlib import Path
import subprocess
from pathlib import Path
def eingabe_nicht_leer(prompt):
    while True:
        wert = input(prompt).strip()
        if wert:
            return wert
        print("Eingabe darf nicht leer sein. Bitte erneut eingeben.")

def bestehende_tickets_anzeigen():
    print("\n--- Bestehende Tickets ---")
    try:
        with open("data/tickets.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for ticket in reader:
                print(
                    f"ID: {ticket.get('ticket_id', '-')} | "
                    f"Problem: {ticket.get('problem', '-')} | "
                    f"Priorität: {ticket.get('prioritaet', ticket.get('priorität', '-'))} | "
                    f"Status: {ticket.get('status', '-')}"
                )
    except FileNotFoundError:
        print("Datei data/tickets.csv wurde nicht gefunden.")
    except OSError as e:
        print(f"Fehler beim Lesen von data/tickets.csv: {e}")


def benutzerliste_anzeigen():
    print("\n--- Benutzerliste ---")
    try:
        with open("data/benutzer.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for benutzer in reader:
                username = benutzer.get("username", "-")
                name = benutzer.get("name", "-")
                abteilung = benutzer.get("abteilung", "-")
                rolle = benutzer.get("rolle", "-")
                status = benutzer.get("status", "").strip()
                print(f"{username} | {name} | {abteilung} | {rolle} | Status: {status}")
                if status.lower() != "aktiv":
                    print("  Achtung: Dieser Benutzer ist nicht aktiv")
    except FileNotFoundError:
        print("Datei data/benutzer.csv wurde nicht gefunden.")
    except OSError as e:
        print(f"Fehler beim Lesen von data/benutzer.csv: {e}")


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
def logdatei_durchsuchen():
    print("\n--- Logdatei durchsuchen ---")
    suchwort = eingabe_nicht_leer("Suchwort eingeben (z. B. ERROR, WARN, FAILED): ")
    try:
        treffer = 0
        with open("logs/server.log", "r", encoding="utf-8") as file:
            for zeile in file:
                if suchwort.lower() in zeile.lower():
                    print(zeile.strip())
                    treffer += 1
        if treffer == 0:
            print(f"Keine Einträge für '{suchwort}' gefunden.")
        else:
            print(f"Gefundene Zeilen: {treffer}")
    except FileNotFoundError:
        print("Logdatei logs/server.log wurde nicht gefunden.")
    except OSError as e:
        print(f"Fehler beim Lesen der Logdatei: {e}")


def ordner_analysieren():
    print("\n--- Ordner analysieren ---")
    eingabe_pfad = eingabe_nicht_leer("Ordnerpfad eingeben (z. B. . oder data): ")
    try:
        pfad = Path(eingabe_pfad)
        if pfad.exists() and pfad.is_dir():
            dateien = 0
            ordner = 0
            for eintrag in pfad.iterdir():
                if eintrag.is_file():
                    dateien += 1
                elif eintrag.is_dir():
                    ordner += 1
            print(f"Ordner: {pfad.resolve()}")
            print(f"Dateien: {dateien}")
            print(f"Unterordner: {ordner}")
        else:
            print("Der Ordner wurde nicht gefunden.")
    except OSError as e:
        print(f"Fehler bei der Ordneranalyse: {e}")

def main():
    while True:
        zeige_menue()
        auswahl = input("Auswahl eingeben: ").strip()

        if auswahl == "1":
            print("-> Neues Ticket erstellen")
        elif auswahl == "2":
            bestehende_tickets_anzeigen()
        elif auswahl == "3":
            benutzerliste_anzeigen()
        elif auswahl == "4":
            inventarliste_anzeigen()
        elif auswahl == "5":
            logdatei_durchsuchen()
        elif auswahl == "6":
            ordner_analysieren()
        elif auswahl == "7":
            systemreport_erstellen()
        elif auswahl == "8":
            print("Programm wird beendet.")
            break
        else:
            print("Ungültige Auswahl! Bitte eine Zahl von 1 bis 8 eingeben.")
def inventarliste_anzeigen():
    print("\n--- Inventarliste ---")
    warn_status = {"defekt", "wartung", "verloren"}
    try:
        with open("data/inventar.csv", "r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            for geraet in reader:
                geraete_id = geraet.get("geraete_id", geraet.get("id", "-"))
                bezeichnung = geraet.get("geraet", geraet.get("name", geraet.get("typ", "-")))
                standort = geraet.get("standort", "-")
                status = geraet.get("status", "").strip()
                print(f"{geraete_id} | {bezeichnung} | Standort: {standort} | Status: {status}")
                if status.lower() in warn_status:
                    print(f"  Warnung: Gerät hat den Status '{status}'!")
    except FileNotFoundError:
        print("Datei data/inventar.csv wurde nicht gefunden.")
    except OSError as e:
        print(f"Fehler beim Lesen von data/inventar.csv: {e}")   
def systemreport_erstellen():
    print("\n--- Systemreport erstellen ---")
    try:
        jetzt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        arbeitsverzeichnis = Path.cwd()
        anzahl_dateien = sum(1 for p in arbeitsverzeichnis.rglob("*") if p.is_file())

        befehl_ergebnis = subprocess.run(
            ["uname", "-a"],
            capture_output=True,
            text=True,
            check=False,
        )
        sys_info = (befehl_ergebnis.stdout or befehl_ergebnis.stderr).strip()

        hat_warn = False
        hat_error = False
        log_pfad = Path("logs/server.log")
        if log_pfad.exists():
            with open(log_pfad, "r", encoding="utf-8") as log_file:
                for zeile in log_file:
                    if "WARN" in zeile.upper():
                        hat_warn = True
                    if "ERROR" in zeile.upper():
                        hat_error = True
            log_zusammenfassung = (
                f"WARN gefunden: {'Ja' if hat_warn else 'Nein'} | "
                f"ERROR gefunden: {'Ja' if hat_error else 'Nein'}"
            )
        else:
            log_zusammenfassung = "Logdatei logs/server.log nicht gefunden."

        Path("reports").mkdir(exist_ok=True)
        report_pfad = Path("reports/system_report.txt")
        with open(report_pfad, "w", encoding="utf-8") as report_file:
            report_file.write("=== Systemreport ===\n")
            report_file.write(f"Datum und Uhrzeit: {jetzt}\n")
            report_file.write(f"Aktuelles Arbeitsverzeichnis: {arbeitsverzeichnis}\n")
            report_file.write(f"Anzahl Dateien im Projektordner: {anzahl_dateien}\n")
            report_file.write(f"Systembefehl (uname -a): {sys_info}\n")
            report_file.write(f"Log-Zusammenfassung: {log_zusammenfassung}\n")

        print(f"Systemreport wurde in '{report_pfad}' erstellt!")
    except OSError as e:
        print(f"Fehler beim Erstellen des Systemreports: {e}")
if __name__ == "__main__":
    main()