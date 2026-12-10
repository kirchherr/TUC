# Messdaten mit dem TUC-Pilot auswerten

Der Pilot liest einen CSV-Export mit einer Mess-ID und vier numerischen
Merkmalen pro Zeile. Jeder Datensatz erhält einen Score für die manuelle
Sichtung. Die Ergebnisdatei enthält die ursprüngliche Mess-ID sowie die
Identitäten von Modell, Profil, Eingabe, Programm, Batch und Einzelrequest.

## Einen Messdatenexport anschließen

1. **Spalten und Gewichte festlegen.** Die Einstellungen nennen die
   Mess-ID-Spalte, das CSV-Format, vier Paare aus Spalte und Gewicht sowie
   den konstanten Term `bias`. Das Team bestimmt die Gewichte anhand seiner
   fachlichen Referenz und verwendet die dazu passenden Einheiten im Export.
   Zusatzspalten wie der Messzeitpunkt sind zulässig.
   [Beispieleinstellungen](example/settings.json)
2. **Auftrag erstellen.** `setup` prüft den ersten Export und schreibt das
   lineare TUC-Modell zusammen mit dem passenden Spaltenprofil in eine
   Auftragsdatei. Bewahre für jede freigegebene Änderung eine eigene Version
   auf. Neu eintreffende Lieferungen verwenden die ausgewählte Auftragsdatei.
3. **Lieferung auswerten.** `run` prüft jede Lieferung und verwendet den
   vorhandenen TUC-CPU-Pfad. Für die Auswertung braucht die Python-Umgebung
   das geprüfte TUC-Wheel und einen Linux-x86-64-Host mit lokalem Docker-Socket.
   `setup` und `check` führen die Datenprüfung ohne nativen Lauf aus.
   [Laufzeitvoraussetzungen](../../docs/BOUNDED_CPU_APPLICATION.md#requirements)

```sh
python -I integration/measurement_pilot/run_pilot.py setup messdaten.csv \
  --settings einstellungen.json --output auftrag-v1.json

python -I integration/measurement_pilot/run_pilot.py check messdaten.csv \
  --job auftrag-v1.json

python -I integration/measurement_pilot/run_pilot.py run messdaten.csv \
  --job auftrag-v1.json --output lauf-001.json
```

CSV-Dateien verwenden UTF-8 und dürfen einen BOM enthalten. Das Profil
unterstützt Komma, Semikolon und Tabulator als Spaltentrenner. Dezimalpunkt
oder Dezimalkomma werden explizit gewählt. Exportiere Zahlen ohne
Tausendertrennzeichen. Der Pilot verarbeitet 1–16 Datensätze, höchstens
64 Spalten und 256 KiB pro CSV. Mess-IDs müssen eindeutig sein. Numerische
Mess-IDs und druckbare Unicode-Zeichen sind zulässig.

`check` liefert den Datensatzumfang und die Digests. `run` prüft zuerst die
ganze Lieferung. Die bestehenden TUC-Prüfungen arbeiten auf einer privaten
Kopie des geprüften Modells und des erzeugten Batches. Das Ergebnis wird
nach erfolgreicher Ausführung, Aufräumen und Identitätsprüfung unter einem
neuen Dateinamen veröffentlicht. Ein vorhandenes Resultat bleibt
erhalten. Lege CSV, Auftragsdatei und Resultat zusammen mit der Identität
des eingesetzten Wheels ab. Bei `--job` enthält das Resultat auch den
SHA-256 der verwendeten Auftragsdatei.

Für bereits vorhandene TUC-Modelle akzeptieren `check` und `run` weiterhin
`--model model.json --profile profil.json`. Das Modell braucht einen variablen
FP32-Eingang `x` der Form `[1, 4]` und einen öffentlichen `score` der Form
`[1, 1]`. `tuc-cpu-app inspect-model model.json` zeigt den Modelldigest
für die Profilbindung. [Modellbeispiel](example/model.json) ·
[Profilbeispiel](example/profile.json)

## Fehler beheben

| Meldung | Handlung |
| --- | --- |
| `CSV is missing a column listed in the profile` | Header und Feldnamen im Profil abgleichen. |
| `CSV record … needs a finite FP32 number` | Gemeldeten Datensatz, Merkmalsposition und Dezimalzeichen prüfen. |
| `The model digest differs from the profile` | Das zum Profil gehörige Modell wählen oder Profil und neue Modellversion gemeinsam freigeben. |
| `tuc-cpu-app: environment_rejection` oder `build_failed` | Lokalen Docker-Dienst, Zugriff und Build-Voraussetzungen prüfen. |
| `The output file already exists` | Für den neuen Auftrag oder Lauf einen eigenen Dateinamen angeben. |

## Nativen Linux-Test für den gemergten Stand

Installiere in einer isolierten Linux-Python-Umgebung das geprüfte Wheel des
gemergten Stands und halte seine Revision und SHA-256 im Testprotokoll fest.
Das Prüfskript erstellt einen Auftrag, vergleicht den nativen Lauf mit
der Vorschau und prüft die Ablehnung einer unvollständigen Lieferung. Die
Sollwerte für die drei Datensätze sind 1,0, −0,5 und 1,75. Der Test legt
Auftrag, Vorschau und das geprüfte Ergebnis im angegebenen Verzeichnis ab.
[Synthetische Messdaten](example/measurement_export.csv)

```sh
result_dir="$(mktemp -d)"
python -I integration/measurement_pilot/linux_smoke.py "$result_dir"
```

Für den Einsatzvergleich verwendet das Team sein eigenes Modell, seinen
Messdatenexport und seine Sollwerte. Die Pilotziele sind im lokalen
Produktivitätsentwurf unter `tmp/productivity-pilot/README.md` dokumentiert.
