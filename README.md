# Liebst du mich noch? Das Spiel · Version 2

Das Spiel zum Buch „Liebst du mich noch?“ von Holger (BeziehungsUpdate). Ein kooperatives Paarspiel: Beide spielen gemeinsam gegen die Schleife, das Muster, in das ein Paar immer wieder rutscht.

Version 2: die überarbeitete Fassung. Die erste Fassung liegt im Repository `liebst-du-mich-noch-spiel-v1`.

## Inhalt

| Datei oder Ordner | Inhalt |
|---|---|
| `index.html` | Die Online-App, eine einzelne Datei ohne Abhängigkeiten, läuft auch offline |
| `Liebst-du-mich-noch-Das-Spiel-V2.pdf` | Druckversion mit Anleitung, Spielplan, Karten und Arbeitsblättern |
| `quellcode/` | Kartentexte und Skripte, aus denen App und PDF erzeugt werden |
| `assets/` | Schriften (Fraunces, Plus Jakarta Sans, SIL Open Font License) und Logo |

Eingaben bleiben nur im Browser des jeweiligen Geräts (localStorage). Es werden keine Daten an einen Server geschickt.

## Was gegenüber Version 1 neu ist

- Startseite mit drei Wegen: fünf Minuten, ein Abend, „Es kracht gerade“
- Notfallmodus: Pause mit Rückkehrzeit, Atemhilfe, Sätze zum Wiedereinstieg
- Spielbalance: Nur jeder zweite Funke schiebt die Schleife zurück, jede dritte übersprungene Karte (außer Tiefgang) schiebt sie vor
- Kein Vorwurf-Button, Musterkarten mit der Regel „Jeder ordnet nur sich selbst ein“
- Sicherheitsabfrage vor Gesprächstraining, Reparatur und Intensität Tief
- Vorschläge auf Basis des Beziehungschecks
- Karten zu allen 18 Buchkapiteln, erreichbar über `#kapitel-1` bis `#kapitel-18`
- QR-Codes für das Buch auf der letzten Seite der Druckversion
- Helles und dunkles Design, neutralere Sprache („das Gegenüber“)

## Verbindungsfunktionen

- **Zu zweit auf zwei Handys:** Ein Gerät lädt per QR-Code oder fünfstelligem Code ein. Runden mit wirklich verdeckten Antworten und gleichzeitigem Aufdecken.
- **Frage des Tages:** Einmaliger Paarcode, danach jeden Tag dieselbe Frage. Antworten reisen als mit AES-GCM verschlüsselte Links über den eigenen Messenger. Kein Server nötig. Tägliche Erinnerung als Kalenderdatei.
- **Seminarmodus:** Leitung am Beamer, Teilnehmende mit dem Handy. Anonyme Abstimmungen, Skalen mit Balkendiagramm, offene Fragen als Pinnwand mit Ausblenden-Funktion.

Zwei-Handy- und Seminarmodus nutzen WebRTC über die Bibliothek [PeerJS](https://peerjs.com) (MIT-Lizenz, in `quellcode/lib/` eingebunden). Den Verbindungsaufbau vermittelt der öffentliche PeerJS-Dienst, die Inhalte laufen verschlüsselt direkt zwischen den Geräten. Für Tests oder einen eigenen Vermittlungsserver lässt sich mit `?peer=host:port` ein anderer PeerJS-Server angeben. QR-Codes erzeugt [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) (MIT-Lizenz).

Die QR-Codes zeigen auf `https://events78.github.io/liebst-du-mich-noch-spiel-v2/`. Ändert sich die Adresse, `BASE` in `quellcode/build.py` anpassen und neu erzeugen.

## Online stellen mit GitHub Pages

1. Repository öffentlich stellen: Settings → General → Danger Zone → Change visibility.
2. Settings → Pages → Source „Deploy from a branch“, Branch `main`, Ordner `/ (root)`.
3. Nach ein bis zwei Minuten läuft das Spiel unter `https://events78.github.io/liebst-du-mich-noch-spiel-v2/`.

## Neu erzeugen

Voraussetzungen: Python 3 mit `qrcode`, Node.js mit `playwright` und Chromium für das PDF.

```bash
python3 quellcode/build_app.py   # schreibt index.html
python3 quellcode/build.py       # schreibt quellcode/spiel.html
node quellcode/render.js         # erzeugt das Druck-PDF
```

Die Kartentexte stehen in `karten.py`, `extra.py`, `neu.py` und `eltern.py`. Eigene Karten lassen sich auch direkt in der App anlegen und als Paket exportieren.

## Hinweis

Das Spiel ersetzt keine Paarberatung und keine Therapie. Bei Gewalt, Drohungen oder Angst: Notruf 110, Hilfetelefon Gewalt gegen Frauen 116 016, Hilfetelefon Gewalt an Männern 0800 1239900.

Texte, Kartenideen und Logo © Holger, BeziehungsUpdate. Alle Rechte vorbehalten.
