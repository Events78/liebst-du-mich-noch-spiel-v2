import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import json, base64, sys
sys.path.insert(0, HERE)
from karten import PERSPEKTIVEN, MUSTER, KAMERA, UEBERSETZER, WERKZEUG, WOCHE
from extra import SZENEN, REFERENZ
from eltern import ELTERN
from neu import *

def b64(p, mime): return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()
F = os.path.join(HERE, "..", "assets", "fonts") + "/"
fonts = ""
for fam, file, w, st in [("Fraunces","fraunces-latin-600-normal.woff2",600,"normal"),("Fraunces","fraunces-latin-500-italic.woff2",500,"italic"),
                         ("Jakarta","plus-jakarta-sans-latin-400-normal.woff2",400,"normal"),("Jakarta","plus-jakarta-sans-latin-700-normal.woff2",700,"normal"),
                         ("Jakarta","plus-jakarta-sans-latin-800-normal.woff2",800,"normal")]:
    fonts += f"@font-face{{font-family:{fam};src:url({b64(F+file,'font/woff2')}) format('woff2');font-weight:{w};font-style:{st};font-display:swap}}\n"
LOGO = b64(os.path.join(HERE, "..", "assets", "logo.jpg"), "image/jpeg")

ANLEITUNG = """
<h2 style="font-size:30px;margin-bottom:10px">So funktioniert das Spiel</h2>
<p>Das ist Version 2. Neu sind die Startseite mit drei Wegen, der Notfallmodus „Es kracht gerade“, Karten zu jedem Buchkapitel, Vorschläge nach eurem Beziehungscheck und ein dunkles Abenddesign über den Mond-Knopf oben.</p>
<p>Das Spiel übersetzt die Gedanken aus „Liebst du mich noch?“ in etwas, das ihr gemeinsam tun könnt. Ihr spielt nicht gegeneinander. Euer Gegner ist die Schleife: das Muster, in das ihr als Paar immer wieder rutscht, obwohl keiner von euch das will. Ein Gerät reicht, ihr sitzt zusammen davor.</p>
<h3>Der Kompassabend</h3>
<p>Wer dran ist, würfelt. Die Zahl bestimmt eine der sechs Perspektiven: Sicherheit, Respekt, Verantwortung, Entwicklung, Freiheit, Lebendigkeit. Die Karte dreht sich um. Bei einer Frage antwortet die ziehende Person, danach fasst das Gegenüber die Antwort zusammen. Erst wenn sich die erste Person richtig verstanden fühlt, gibt es ein Herz. Übungen und Gemeinsam-Karten macht ihr zusammen. Tiefgangkarten nur, wenn ihr beide nickt. Sie schieben die Schleife ein Feld zurück.</p>
<p>Nach jeder vollen Runde rückt die Schleife vor. Wer bei sich selbst ein Muster bemerkt und es laut sagt, schiebt sie zurück. Jede dritte übersprungene Frage, Übung oder Gemeinsam-Karte schiebt sie vor. Tiefgang bleibt immer frei. Die Werkzeuge „Danke“, „Mein Anteil“ und „Hab ich dich richtig verstanden?“ helfen ebenfalls. Jede Karte darf übersprungen werden, ohne Begründung.</p>
<h3>Der Musterdetektiv</h3>
<p>Bei „Kamera oder Kopf“ wählt jeder verdeckt, ob ein Satz eine Beobachtung oder eine Deutung ist. Bei den fremden Paaren erkennt ihr Muster an anderen, bevor ihr beim Selbstblick die Karte wählt, die zu euch selbst passt. Für geheime Wahlen reicht ihr das Gerät weiter, das Gegenüber schaut kurz weg. Zum Schluss beschreibt ihr eure gemeinsame Schleife und gebt ihr einen Namen.</p>
<h3>Das schwierige Gespräch und die Reparatur</h3>
<p>Beide führen Schritt für Schritt durch ein echtes Thema, mit Rederecht, Timer und Satzanfängen. Vereinbarungen landen auf der Startseite, damit ihr sie wiederfindet.</p>
<h3>Mehr Leichtigkeit im Kompassabend</h3>
<p>Vor dem Spiel wählt ihr eine Intensität. Nach ernsten Karten folgt eine Funkenrunde mit einer leichten Karte: eine gute Nachricht, ein kleines Abenteuer am Tisch, eine Berührung, eine Ratefrage, eine Erinnerung oder etwas mit Augenzwinkern. Jeder zweite gespielte Funke schiebt die Schleife zurück. Ab und zu taucht ein Ereignis auf, und jeder Abend endet mit einem warmen Satz.</p>
<h3>Weitere Spielweisen</h3>
<p>„Wie gut kennst du mich?“ ist ein Ratespiel mit verdeckten Antworten. Der Fünf-Minuten-Abend passt in jeden Alltag. Beim Spaziergang liest die App die Karten vor. Das Stressgespräch hilft, Belastungen von außen gemeinsam aufzufangen.</p>
<h3>Dranbleiben</h3>
<p>Die Saison führt euch sechs Wochen lang durch Themen aus dem Buch, jede Woche mit einem Wenn-dann-Plan. Beim Bewunderungs-Bingo sammelt jeder, was er beim Gegenüber Gutes bemerkt. Der Beziehungscheck zeigt mit vier Fragen euren Verlauf. Abzeichen auf der Startseite markieren, was ihr geschafft habt. Es gibt keine Strafen für Pausen.</p>
<h3>Zu zweit auf zwei Handys</h3>
<p>Ein Handy lädt ein, das andere scannt den QR-Code oder tippt den Code ein. Danach wählt einer eine Runde: Wie gut kennst du mich?, gleiche Frage, Kamera oder Kopf, Muster-Selbstblick oder eine gemeinsame Einschätzung von 0 bis 6. Jeder antwortet auf dem eigenen Gerät, aufgedeckt wird erst, wenn beide fertig sind.</p>
<h3>Frage des Tages</h3>
<p>Ihr verbindet eure Handys einmal über einen Paarcode. Danach gibt es jeden Tag dieselbe Frage für euch beide. Jeder antwortet, wann es passt, und schickt seine Antwort als Link per Messenger. Der Link ist mit eurem Paarcode verschlüsselt. Die Antwort des Gegenübers wird erst sichtbar, wenn du selbst geantwortet hast. Eine tägliche Kalendererinnerung lässt sich in den Einstellungen herunterladen.</p>
<h3>Seminarmodus</h3>
<p>Für Paarseminare und Workshops. Die Leitung öffnet den Seminarmodus am Laptop mit Beamer, die Teilnehmenden scannen den QR-Code mit dem Handy. Es gibt Abstimmungen zu Kamera oder Kopf, fremden Paaren und dem eigenen Muster, Einschätzungen von 0 bis 6 mit Balkendiagramm und offene Fragen als anonyme Pinnwand. Einzelne Antworten kann die Leitung ausblenden. Es werden keine Namen übertragen und nichts gespeichert.</p>
<h3>Datenschutz bei den Verbindungen</h3>
<p>Zwei-Handy-Modus und Seminarmodus verbinden die Geräte direkt miteinander. Den ersten Kontakt stellt der kostenlose Vermittlungsdienst PeerJS her. Er sieht dabei die Internetadressen der Geräte, aber keine Inhalte. Die Inhalte laufen verschlüsselt direkt zwischen den Geräten, in manchen Netzen verschlüsselt über einen Weiterleitungsserver von PeerJS. Die Frage des Tages braucht gar keinen Dienst: Die Antworten reisen nur in euren eigenen Nachrichten.</p>
<h3>Wenn es kracht</h3>
<p>Der Notfallmodus führt in vier Schritten durch einen eskalierenden Streit: Pause mit Rückkehrzeit, mindestens zwanzig Minuten Beruhigung mit Atemhilfe, ein Satz zum Wiedereinstieg und die Entscheidung, wie es weitergeht. Dahinter steht die Forschung zur emotionalen Überflutung: Wer körperlich im Alarm ist, kann nicht zuhören.</p>
<h3>Sicherheit</h3>
<p>Vor dem Gesprächstraining, der Reparatur und der Intensität Tief fragt die App, ob ihr euch beide sicher genug fühlt. Wer Nein sagt, bekommt Hilfenummern und einen leichteren Vorschlag. Musterkarten tragen den Hinweis, dass jeder nur sich selbst einordnet, damit sie nicht zur Munition werden.</p>
<h3>Woher die Ideen kommen</h3>
<p>Die Gute-Nachrichten-Karten beruhen auf Shelly Gables Forschung zum aktiv-konstruktiven Reagieren. Sie gehört zu den gut replizierten Befunden der Paarforschung. Die Neuland-Karten folgen Arthur Arons Modell der Selbsterweiterung: Gemeinsame neue Erfahrungen heben die Zufriedenheit, die Effekte sind real und eher moderat. „Wie gut kennst du mich?“, „Unsere Geschichte“ und „Träume im Konflikt“ stammen aus der Arbeit von John Gottman. Seine Beobachtungsstudien sind einflussreich, seine Vorhersagezahlen werden aber methodisch kritisiert. Die Berührungskarten beziehen sich auf Studien von James Coan, nach denen Händchenhalten mit dem Partner Stressreaktionen dämpft, und auf den Sensate Focus von Masters und Johnson. Das Stressgespräch folgt Guy Bodenmanns Konzept der dyadischen Bewältigung, das auch in kontrollierten Studien untersucht ist. Bingo und Dankessätze stützen sich auf Sara Algoes Forschung zur Dankbarkeit. Die Wenn-dann-Pläne gehen auf Peter Gollwitzer zurück, ein sehr robuster Befund. Die Augenzwinkern-Karten nutzen das Externalisieren aus der narrativen Therapie. Humor hilft Paaren vor allem dann, wenn er verbindet und niemanden abwertet.</p>
<h3>Erweitern</h3>
<p>Unter „Eigene Karten und Pakete“ schreibt ihr eigene Karten für jeden Stapel, legt Themenpakete an und schaltet Erweiterungen an oder aus. Ein Beispielpaket für Eltern ist schon dabei. Pakete lassen sich als Datei exportieren und auf einem anderen Gerät oder bei anderen Paaren importieren.</p>
<p>Alles, was ihr eintragt, bleibt nur in diesem Browser auf diesem Gerät gespeichert. Es wird nichts an einen Server geschickt.</p>
<div class="safe"><b>Wichtig.</b> Dieses Spiel ersetzt keine Paarberatung und keine Therapie. Es eignet sich für Paare, die sich grundsätzlich sicher miteinander fühlen. Wenn Gewalt, Drohungen, Kontrolle oder Angst vor dem Partner eine Rolle spielen, legt das Spiel weg und holt euch Unterstützung. Hilfetelefon Gewalt gegen Frauen: 116 016. Hilfetelefon Gewalt an Männern: 0800 1239900. Telefonseelsorge: 0800 111 0 111. Für Paargespräche mit Begleitung helfen Ehe-, Familien- und Lebensberatungsstellen in eurer Nähe.</div>
"""

REGELN = ["Ein Thema pro Gespräch.","Erst die Kamera, dann der Kopf: beschreiben vor deuten.","Von sich sprechen: Gefühl, Bedürfnis, Bitte.","Zuerst verstehen, dann lösen.","Pause ist erlaubt, immer mit Rückkehrzeit.","Niemand muss etwas sagen, was er nicht sagen will."]
REPARATUR = [
 ("Benennen","„Gestern habe ich …“","Konkret und ohne Abschwächung. Was ist passiert, so wie die Kamera es gesehen hätte?"),
 ("Wirkung anerkennen","„Ich verstehe, dass das für dich … war.“","Die Wirkung zählt mehr als die Absicht. Die Erklärung kommt später."),
 ("Verantwortung übernehmen","„Das war mein Anteil.“","Ohne „aber“ und ohne den Anteil des Gegenübers dagegenzurechnen."),
 ("Verstehen","„Was hat dich daran am meisten getroffen?“","Zuhören und nachfragen. Das Gegenüber darf sagen, was noch fehlt."),
 ("Verändern","„Nächstes Mal werde ich …“","Etwas Kleines und Überprüfbares. Im nächsten Schritt schreibt ihr es auf."),
]

D = {
 "persp":[{"key":k,"name":n,"color":c,"leit":l,"cards":[{"t":t,"txt":x} for t,x in cs]} for k,n,c,l,cs in PERSPEKTIVEN],
 "muster":[{"name":a,"zeigt":b,"unter":c,"aus":d} for a,b,c,d in MUSTER],
 "szenen":[{"name":a,"szene":b,"loes":c} for a,b,c in SZENEN],
 "kamera":[{"satz":a,"kd":b,"hin":c} for a,b,c in KAMERA],
 "uebersetzer":[{"vor":a,"bsp":b} for a,b in UEBERSETZER],
 "woche":[{"name":a,"txt":b} for a,b in WOCHE],
 "werkzeug":[{"name":a,"satz":b,"regel":c} for a,b,c in WERKZEUG],
 "eltern":[{"deck":a,"t":b,"txt":c} for a,b,c in ELTERN],
 "gute":[{"name":a,"txt":b} for a,b in GUTE],
 "stile":STILE,
 "neuland":[{"typ":a,"name":b,"txt":c} for a,b,c in NEULAND],
 "beruehrung":[{"name":a,"txt":b} for a,b in BERUEHRUNG],
 "kennen":[{"txt":a} for a in KENNEN],
 "geschichte":[{"typ":a,"txt":b} for a,b in GESCHICHTE],
 "humor":[{"name":a,"txt":b} for a,b in HUMOR],
 "ereignis":[{"name":a,"txt":b} for a,b in EREIGNIS],
 "abschluss":ABSCHLUSS, "bingo":BINGO, "saison":SAISON, "check":CHECK, "stresshinweise":STRESS_HINWEISE,
 "repsaetze":REPSAETZE, "tagesfragen":TAGESFRAGEN, "semskala":SEMINAR_SKALA, "semoffen":SEMINAR_OFFEN, "kapitel":KAPITEL,
 "regeln":REGELN, "reparatur":REPARATUR, "referenz":REFERENZ, "anleitung":ANLEITUNG,
}
js = json.dumps(D, ensure_ascii=False).replace("<", "\\u003c")
t = open(os.path.join(HERE, "app_tpl.html")).read()
t = t.replace("__FONTS__", fonts).replace("__LIBS__", open(os.path.join(HERE,"lib","peerjs.min.js")).read()+"\n"+open(os.path.join(HERE,"lib","qrcode.js")).read()).replace("__NET__", open(os.path.join(HERE,"net_v2.js")).read()).replace("__CSS__", open(os.path.join(HERE, "style_v2.css")).read()).replace("__LOGO__", LOGO).replace("__DATA__", js)
open(os.path.join(HERE, "..", "index.html"),"w").write(t)
print("ok", len(t)//1024, "KB")
