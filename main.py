# Importiert das Modul 'csv', um CSV-Dateien (Tabellen) einfach Zeile für Zeile auszulesen
import csv

# Importiert 'datetime', um das aktuelle Datum und die Uhrzeit für den Systemreport zu holen
from datetime import datetime

# Importiert 'Path' aus 'pathlib', um bequem und betriebssystemunabhängig mit Ordnern und Dateipfaden zu arbeiten
from pathlib import Path

# Importiert 'subprocess', um Systembefehle aus dem Terminal (z. B. 'uname -a') auszuführen
import subprocess


# Hilfsfunktion: Fragt den Benutzer so lange nach einer Eingabe, bis etwas eingegeben wurde (keine leere Zeile)
def eingabe_nicht_leer(prompt):
    # Endlosschleife, die erst durch 'return' verlassen wird, wenn die Eingabe gültig ist
    while True:
        # Liest die Benutzereingabe ein und entfernt überflüssige Leerzeichen am Anfang und Ende
        wert = input(prompt).strip()
        # Prüft, ob die Eingabe nicht leer ist
        if wert:
            # Gibt den eingegebenen Text an die aufrufende Funktion zurück
            return wert
        # Fehlermeldung, falls der Benutzer nur Enter gedrückt hat
        print("Eingabe darf nicht leer sein. Bitte erneut eingeben.")


# Aufgabe 2: Erfasst ein neues Support-Ticket und speichert es in einer Textdatei
def neues_ticket_erstellen():
    # Gibt eine Überschrift für diesen Menüpunkt auf der Konsole aus
    print("\n--- Neues Ticket erstellen ---")
    # Fragt den Namen des Melders ab (darf nicht leer sein)
    name = eingabe_nicht_leer("Name: ")
    # Fragt die Abteilung des Melders ab
    abteilung = eingabe_nicht_leer("Abteilung: ")
    # Fragt die Problembeschreibung ab
    problem = eingabe_nicht_leer("Problem: ")
    # Fragt die Dringlichkeit (Priorität) des Tickets ab
    prioritaet = eingabe_nicht_leer("Priorität (z. B. niedrig, mittel, hoch): ")
    # Fragt den aktuellen Bearbeitungsstatus ab
    status = eingabe_nicht_leer("Status (z. B. offen, in Bearbeitung): ")

    # Startet einen try-Block für die Fehlerbehandlung beim Schreiben in die Datei
    try:
        # Stellt sicher, dass der Ordner 'tickets' existiert (erstellt ihn, falls er fehlt)
        Path("tickets").mkdir(exist_ok=True)
        # Öffnet 'tickets/neue_tickets.txt' im Anhänge-Modus ('a' = append) mit UTF-8-Zeichenkodierung
        with open("tickets/neue_tickets.txt", "a", encoding="utf-8") as file:
            # Schreibt den Namen in die Datei und macht einen Zeilenumbruch (\n)
            file.write(f"Name: {name}\n")
            # Schreibt die Abteilung in die Datei
            file.write(f"Abteilung: {abteilung}\n")
            # Schreibt das Problem in die Datei
            file.write(f"Problem: {problem}\n")
            # Schreibt die Priorität in die Datei
            file.write(f"Priorität: {prioritaet}\n")
            # Schreibt den Status in die Datei
            file.write(f"Status: {status}\n")
            # Schreibt eine Trennlinie aus 30 Bindestrichen zur besseren Übersichtlichkeit
            file.write("-" * 30 + "\n")
        # Bestätigt dem Benutzer, dass das Speichern geklappt hat
        print("Ticket wurde erfolgreich in tickets/neue_tickets.txt gespeichert!")
    # Fängt mögliche Ein-/Ausgabefehler beim Speichern ab (z. B. fehlende Schreibrechte)
    except OSError as e:
        # Gibt eine verständliche Fehlermeldung aus, statt das Programm abstürzen zu lassen
        print(f"Fehler beim Speichern des Tickets: {e}")


# Aufgabe 3: Liest bestehende Tickets aus 'data/tickets.csv' aus und zeigt sie an
def bestehende_tickets_anzeigen():
    # Gibt die Überschrift für die Ticketliste aus
    print("\n--- Bestehende Tickets ---")
    # Startet einen try-Block für die Fehlerbehandlung beim Lesen der CSV-Datei
    try:
        # Öffnet die Datei 'data/tickets.csv' im Lesemodus ('r') mit UTF-8-Kodierung
        with open("data/tickets.csv", "r", encoding="utf-8") as file:
            # Erstellt einen DictReader, der jede CSV-Zeile automatisch als Dictionary (Schlüssel = Spaltenname) liest
            reader = csv.DictReader(file)
            # Geht in einer Schleife jedes einzelne Ticket (jede Zeile) durch
            for ticket in reader:
                # Gibt Ticket-ID, Problem, Priorität und Status formatiert aus (.get() verhindert Abstürze bei fehlenden Spalten)
                print(
                    f"ID: {ticket.get('ticket_id', '-')} | "
                    f"Problem: {ticket.get('problem', '-')} | "
                    f"Priorität: {ticket.get('prioritaet', ticket.get('priorität', '-'))} | "
                    f"Status: {ticket.get('status', '-')}"
                )
    # Fängt den Fehler ab, falls die CSV-Datei nicht am erwarteten Ort liegt
    except FileNotFoundError:
        # Informiert den Benutzer, dass die Datei fehlt
        print("Datei data/tickets.csv wurde nicht gefunden.")
    # Fängt sonstige Lesefehler ab
    except OSError as e:
        # Gibt den genauen Lesefehler aus
        print(f"Fehler beim Lesen von data/tickets.csv: {e}")


# Aufgabe 4: Zeigt alle Benutzer aus 'data/benutzer.csv' an und warnt bei inaktiven Konten
def benutzerliste_anzeigen():
    # Gibt die Überschrift für die Benutzerliste aus
    print("\n--- Benutzerliste ---")
    # Startet einen try-Block zur Absicherung des Dateizugriffs
    try:
        # Öffnet 'data/benutzer.csv' im Lesemodus mit UTF-8-Kodierung
        with open("data/benutzer.csv", "r", encoding="utf-8") as file:
            # Liest die CSV-Zeilen als Dictionaries ein
            reader = csv.DictReader(file)
            # Durchläuft jeden Benutzer in der Liste
            for benutzer in reader:
                # Liest den Benutzernamen aus dem Dictionary
                username = benutzer.get("username", "-")
                # Liest den vollständigen Namen aus
                name = benutzer.get("name", "-")
                # Liest die Abteilung aus
                abteilung = benutzer.get("abteilung", "-")
                # Liest die Rolle aus (z. B. Admin, Mitarbeiter)
                rolle = benutzer.get("rolle", "-")
                # Liest den Status aus und entfernt eventuelle Leerzeichen
                status = benutzer.get("status", "").strip()
                # Gibt alle Benutzerdaten übersichtlich in einer Zeile aus
                print(f"{username} | {name} | {abteilung} | {rolle} | Status: {status}")
                # Prüft (unabhängig von Groß-/Kleinschreibung), ob der Benutzer NICHT aktiv ist
                if status.lower() != "aktiv":
                    # Gibt eine Warnmeldung aus, wenn der Benutzer gesperrt oder inaktiv ist
                    print("  Achtung: Dieser Benutzer ist nicht aktiv")
    # Fängt den Fehler ab, wenn 'benutzer.csv' nicht existiert
    except FileNotFoundError:
        # Gibt eine entsprechende Meldung aus
        print("Datei data/benutzer.csv wurde nicht gefunden.")
    # Fängt andere Datei-Lesefehler ab
    except OSError as e:
        # Gibt die Fehlermeldung auf der Konsole aus
        print(f"Fehler beim Lesen von data/benutzer.csv: {e}")


# Aufgabe 5: Zeigt alle IT-Geräte aus 'data/inventar.csv' an und warnt bei kritischem Status
def inventarliste_anzeigen():
    # Gibt die Überschrift für die Inventarliste aus
    print("\n--- Inventarliste ---")
    # Definiert eine Menge (Set) mit Status-Werten, bei denen eine Warnung erscheinen soll
    warn_status = {"defekt", "wartung", "verloren"}
    # Startet einen try-Block für das sichere Öffnen der CSV-Datei
    try:
        # Öffnet 'data/inventar.csv' zum Lesen
        with open("data/inventar.csv", "r", encoding="utf-8") as file:
            # Liest die Gerätedaten als Dictionaries ein
            reader = csv.DictReader(file)
            # Geht jedes Gerät im Inventar durch
            for geraet in reader:
                # Holt die Geräte-ID (unterstützt die Spaltennamen 'geraete_id' oder 'id')
                geraete_id = geraet.get("geraete_id", geraet.get("id", "-"))
                # Holt die Gerätebezeichnung (unterstützt verschiedene mögliche Spaltennamen)
                bezeichnung = geraet.get("geraet", geraet.get("name", geraet.get("typ", "-")))
                # Holt den Standort des Geräts
                standort = geraet.get("standort", "-")
                # Holt den Status des Geräts und bereinigt Leerzeichen
                status = geraet.get("status", "").strip()
                # Gibt die Informationen zum Gerät aus
                print(f"{geraete_id} | {bezeichnung} | Standort: {standort} | Status: {status}")
                # Prüft, ob der Status in der Warn-Menge ('defekt', 'wartung', 'verloren') enthalten ist
                if status.lower() in warn_status:
                    # Gibt eine Warnung für dieses Gerät aus
                    print(f"  Warnung: Gerät hat den Status '{status}'!")
    # Fängt den Fehler ab, falls 'inventar.csv' fehlt
    except FileNotFoundError:
        # Informiert den Benutzer über die fehlende Datei
        print("Datei data/inventar.csv wurde nicht gefunden.")
    # Fängt sonstige Lesefehler ab
    except OSError as e:
        # Gibt den Fehler aus
        print(f"Fehler beim Lesen von data/inventar.csv: {e}")


# Aufgabe 6: Durchsucht die Server-Logdatei nach einem vom Benutzer eingegebenen Suchwort
def logdatei_durchsuchen():
    # Gibt die Überschrift für die Logsuche aus
    print("\n--- Logdatei durchsuchen ---")
    # Fragt das Suchwort ab (z. B. ERROR, WARN oder einen Benutzernamen)
    suchwort = eingabe_nicht_leer("Suchwort eingeben (z. B. ERROR, WARN, FAILED): ")
    # Startet einen try-Block für den Zugriff auf die Logdatei
    try:
        # Zählvariable für die gefundenen Trefferzeilen
        treffer = 0
        # Öffnet 'logs/server.log' im Lesemodus
        with open("logs/server.log", "r", encoding="utf-8") as file:
            # Liest die Logdatei Zeile für Zeile ein
            for zeile in file:
                # Prüft (ohne Beachtung von Groß-/Kleinschreibung), ob das Suchwort in der Zeile vorkommt
                if suchwort.lower() in zeile.lower():
                    # Gibt die passende Logzeile ohne doppelten Zeilenumbruch aus
                    print(zeile.strip())
                    # Erhöht den Trefferzähler um 1
                    treffer += 1
        # Prüft am Ende, ob überhaupt Treffer gefunden wurden
        if treffer == 0:
            # Meldung, falls kein Eintrag zum Suchwort passt
            print(f"Keine Einträge für '{suchwort}' gefunden.")
        else:
            # Gibt die Gesamtanzahl der gefundenen Logzeilen aus
            print(f"Gefundene Zeilen: {treffer}")
    # Fängt den Fehler ab, falls 'logs/server.log' nicht existiert
    except FileNotFoundError:
        # Gibt eine verständliche Meldung aus
        print("Logdatei logs/server.log wurde nicht gefunden.")
    # Fängt sonstige Lesefehler ab
    except OSError as e:
        # Gibt den aufgetretenen Fehler aus
        print(f"Fehler beim Lesen der Logdatei: {e}")


# Aufgabe 7: Analysiert einen angegebenen Ordner und zählt Dateien sowie Unterordner
def ordner_analysieren():
    # Gibt die Überschrift für die Ordneranalyse aus
    print("\n--- Ordner analysieren ---")
    # Fragt den zu untersuchenden Ordnerpfad ab
    eingabe_pfad = eingabe_nicht_leer("Ordnerpfad eingeben (z. B. . oder data): ")
    # Startet einen try-Block für mögliche Berechtigungs- oder Pfadfehler
    try:
        # Wandelt die Texteingabe in ein Path-Objekt um
        pfad = Path(eingabe_pfad)
        # Prüft, ob der Pfad existiert UND ob es sich wirklich um einen Ordner handelt
        if pfad.exists() and pfad.is_dir():
            # Zähler für direkte Dateien im Ordner
            dateien = 0
            # Zähler für direkte Unterordner im Ordner
            ordner = 0
            # Geht alle Einträge (Dateien und Unterordner) im gewählten Ordner durch
            for eintrag in pfad.iterdir():
                # Prüft, ob der aktuelle Eintrag eine Datei ist
                if eintrag.is_file():
                    # Erhöht den Dateizähler um 1
                    dateien += 1
                # Prüft, ob der aktuelle Eintrag ein Unterordner ist
                elif eintrag.is_dir():
                    # Erhöht den Ordnerzähler um 1
                    ordner += 1
            # Gibt den vollständigen (aufgelösten) Pfad des analysierten Ordners aus
            print(f"Ordner: {pfad.resolve()}")
            # Gibt die gezählte Anzahl an Dateien aus
            print(f"Dateien: {dateien}")
            # Gibt die gezählte Anzahl an Unterordnern aus
            print(f"Unterordner: {ordner}")
        else:
            # Meldung, falls der Pfad nicht existiert oder kein Ordner ist
            print("Der Ordner wurde nicht gefunden.")
    # Fängt Systemfehler (z. B. fehlende Zugriffsrechte) ab
    except OSError as e:
        # Gibt eine verständliche Fehlermeldung aus
        print(f"Fehler bei der Ordneranalyse: {e}")


# Aufgabe 8: Erstellt einen Systemreport und speichert ihn in 'reports/system_report.txt'
def systemreport_erstellen():
    # Gibt die Überschrift für die Report-Erstellung aus
    print("\n--- Systemreport erstellen ---")
    # Startet einen try-Block zur Fehlerbehandlung bei Datei- und Systemzugriffen
    try:
        # Ermittelt das aktuelle Datum und die Uhrzeit als formatierten Text
        jetzt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # Ermittelt das aktuelle Arbeitsverzeichnis des Projekts
        arbeitsverzeichnis = Path.cwd()
        # Zählt alle Dateien im gesamten Projektordner inklusive aller Unterordner (.rglob("*"))
        anzahl_dateien = sum(1 for p in arbeitsverzeichnis.rglob("*") if p.is_file())

        # Führt den Linux-Systembefehl 'uname -a' aus und fängt dessen Ausgabe ab
        befehl_ergebnis = subprocess.run(
            ["uname", "-a"],
            capture_output=True,
            text=True,
            check=False,
        )
        # Speichert die Standardausgabe (oder bei Fehlern die Fehlerausgabe) ohne Leerzeichen am Rand
        sys_info = (befehl_ergebnis.stdout or befehl_ergebnis.stderr).strip()

        # Status-Variablen, ob Warnungen oder Fehler im Log gefunden wurden
        hat_warn = False
        hat_error = False
        # Erstellt ein Path-Objekt für die Logdatei
        log_pfad = Path("logs/server.log")
        # Prüft, ob die Logdatei vorhanden ist
        if log_pfad.exists():
            # Öffnet die Logdatei zum Lesen
            with open(log_pfad, "r", encoding="utf-8") as log_file:
                # Durchläuft jede Zeile der Logdatei
                for zeile in log_file:
                    # Prüft, ob 'WARN' in der Zeile vorkommt
                    if "WARN" in zeile.upper():
                        hat_warn = True
                    # Prüft, ob 'ERROR' in der Zeile vorkommt
                    if "ERROR" in zeile.upper():
                        hat_error = True
            # Erstellt den Zusammenfassungstext für den Report
            log_zusammenfassung = (
                f"WARN gefunden: {'Ja' if hat_warn else 'Nein'} | "
                f"ERROR gefunden: {'Ja' if hat_error else 'Nein'}"
            )
        else:
            # Hinweistext, falls die Logdatei nicht gefunden wurde
            log_zusammenfassung = "Logdatei logs/server.log nicht gefunden."

        # Stellt sicher, dass der Zielordner 'reports' existiert
        Path("reports").mkdir(exist_ok=True)
        # Legt den Dateipfad für den Systemreport fest
        report_pfad = Path("reports/system_report.txt")
        # Öffnet die Report-Datei im Schreibmodus ('w' überschreibt ältere Reports mit dem aktuellen Stand)
        with open(report_pfad, "w", encoding="utf-8") as report_file:
            # Schreibt die Überschrift in den Report
            report_file.write("=== Systemreport ===\n")
            # Schreibt Zeitstempel in den Report
            report_file.write(f"Datum und Uhrzeit: {jetzt}\n")
            # Schreibt das Arbeitsverzeichnis in den Report
            report_file.write(f"Aktuelles Arbeitsverzeichnis: {arbeitsverzeichnis}\n")
            # Schreibt die Gesamtanzahl der Dateien im Projekt in den Report
            report_file.write(f"Anzahl Dateien im Projektordner: {anzahl_dateien}\n")
            # Schreibt das Ergebnis des Systembefehls in den Report
            report_file.write(f"Systembefehl (uname -a): {sys_info}\n")
            # Schreibt die Log-Auswertung in den Report
            report_file.write(f"Log-Zusammenfassung: {log_zusammenfassung}\n")

        # Bestätigt dem Benutzer die erfolgreiche Erstellung des Systemreports
        print(f"Systemreport wurde in '{report_pfad}' erstellt!")
    # Fängt mögliche Fehler beim Schreiben des Reports ab
    except OSError as e:
        # Gibt die Fehlermeldung auf der Konsole aus
        print(f"Fehler beim Erstellen des Systemreports: {e}")


# Aufgabe 1: Gibt das Hauptmenü mit allen verfügbaren Optionen aus
def zeige_menue():
    # Zeigt die Programmüberschrift an
    print("\n=== IT-Support und Systemadmin Diagnose-Tool ===")
    # Gibt alle 8 Menüpunkte nummeriert aus
    print("1 Neues Ticket erstellen")
    print("2 Bestehende Tickets anzeigen")
    print("3 Benutzerliste anzeigen")
    print("4 Inventarliste anzeigen")
    print("5 Logdatei durchsuchen")
    print("6 Ordner analysieren")
    print("7 Systemreport erstellen")
    print("8 Programm beenden")


# Hauptfunktion: Steuert den Programmablauf in einer Dauerschleife bis zum Beenden
def main():
    # Endlosschleife, damit das Menü nach jeder Aktion erneut erscheint
    while True:
        # Zeigt das Auswahlmenü an
        zeige_menue()
        # Liest die Auswahl des Benutzers ein und entfernt Leerzeichen
        auswahl = input("Auswahl eingeben: ").strip()

        # Prüft, welche Zahl eingegeben wurde, und ruft die passende Funktion auf
        if auswahl == "1":
            neues_ticket_erstellen()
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
            # Verabschiedet sich und verlässt mit 'break' die while-Schleife (Programmende)
            print("Programm wird beendet.")
            break
        else:
            # Fehlermeldung, falls eine ungültige Zahl oder Buchstaben eingegeben wurden
            print("Ungültige Auswahl! Bitte eine Zahl von 1 bis 8 eingeben.")


# Startpunkt des Programms: Stellt sicher, dass 'main()' nur läuft, wenn diese Datei direkt gestartet wird
if __name__ == "__main__":
    main()