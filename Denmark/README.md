# Dänemark – Untersuchung historischer Namensmuster

## Projektumfang

Dieser Ordner enthält den aktuellen, dänemarkspezifischen Stand der Untersuchung
von Namens-, Regierungszeit- und Lebensaltermustern in der dänischen
Königsfolge. Die frühere gesamteuropäische Analyse und der verworfene
GitHub-Datensatz wurden nicht übernommen.

## Verbindliche Datenregeln

- Primärquelle der Herrscherliste ist die deutsche Wikipedia.
- Jeder Monarch wird als Person nur einmal geführt, auch bei mehreren
  Regierungszeiten.
- Ko-Herrscher werden einzeln und nach ihrer ersten Königserhebung eingeordnet.
- Für die Primäranalyse beginnt Harald I. im Jahr 958.
- Für Knut II. wird der Regierungsbeginn 1018 verwendet; 1019 dient nur als
  Sensitivitätsfall.
- Regierungsdauer = Endjahr minus Anfangsjahr. Bei unterbrochener Herrschaft
  werden die Teilzeiten addiert, soweit die jeweilige Fragestellung keinen
  historischen Schnittzeitpunkt vorgibt.
- Jahresalter = Todesjahr minus Geburtsjahr. Tage und Monate werden nicht
  berücksichtigt.
- Die Arbeitsgrenze der mittelalterlichen Phase ist das Ende der Herrschaft
  Waldemars III. im Jahr 1329. Das eigentliche Interregnum begann 1332.

## Verzeichnisstruktur

- `reports/`: Hauptbefund und Hypothesenprotokoll.
- `data/`: normalisierte Herrscher-, Biografie- und Regierungsdauerdaten.
- `results/`: maschinenlesbare Ergebnisse sämtlicher dänischer Einzelanalysen.
- `reproduction/`: Python-Skripte zur Reproduktion der Auswertungen.
- `source_snapshot/`: gespeicherter HTML-Stand der deutschen Wikipedia-Liste.
- `requirements.txt`: Python-Abhängigkeiten für Import und Auswertung.

## Wichtigste Dateien

- `reports/daenemark_befund.md`: fortgeschriebener Gesamtbericht.
- `reports/hypothesenprotokoll_daenemark_v2.md`: Definition der Zwei-Phasen-Hypothese.
- `data/daenemark_dewiki.csv`: vollständige normalisierte Königsfolge.
- `data/daenemark_biografische_daten_bis_1329.csv`: Geburts- und Todesjahre bis 1329.
- `results/daenemark_kombinierte_gruppenregel.json`: kombinierter Vergleich von
  Regierungsdauern und Jahresaltern.

## Reproduktion

Die Skripte werden aus dem Projektstamm aufgerufen, zum Beispiel:

```sh
python3 reproduction/regierungsdauer_namensgleiche_daenemark.py
python3 reproduction/kombinierte_gruppenregel_daenemark.py
```

Der Wikipedia-Importer verwendet vorrangig den gespeicherten HTML-Stand unter
`source_snapshot/`; nur wenn dieser fehlt, wird die deutsche Wikipedia erneut
abgerufen. Die erforderlichen Pakete sind in `requirements.txt` aufgeführt.

## Methodischer Status

Die für Dänemark nach Sichtung formulierten Motivklassen und Gruppenregeln sind
explorativ. Ihre dänischen p-Werte sind suchkorrigiert, soweit im jeweiligen
Ergebnis dokumentiert, stellen aber keine unabhängige Bestätigung dar. Eine
Bestätigung erfordert die unveränderte Anwendung auf weitere Länderlisten.
