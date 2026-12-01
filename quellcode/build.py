import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
import base64, html, math
from karten import PERSPEKTIVEN, MUSTER, KAMERA, UEBERSETZER, WERKZEUG, WOCHE
from extra import SZENEN, REFERENZ
from neu import *

def b64(p, mime):
    return f"data:{mime};base64," + base64.b64encode(open(p, "rb").read()).decode()

F = os.path.join(HERE, "..", "assets", "fonts") + "/"
LOGO = b64(os.path.join(HERE, "..", "assets", "logo.jpg"), "image/jpeg")
fonts = ""
for fam, file, w, st in [("Fraunces","fraunces-latin-600-normal.woff2",600,"normal"),("Fraunces","fraunces-latin-500-italic.woff2",500,"italic"),
                         ("Jakarta","plus-jakarta-sans-latin-400-normal.woff2",400,"normal"),("Jakarta","plus-jakarta-sans-latin-600-normal.woff2",600,"normal"),
                         ("Jakarta","plus-jakarta-sans-latin-700-normal.woff2",700,"normal"),("Jakarta","plus-jakarta-sans-latin-800-normal.woff2",800,"normal")]:
    fonts += f"@font-face{{font-family:{fam};src:url({b64(F+file,'font/woff2')}) format('woff2');font-weight:{w};font-style:{st}}}\n"

NAVY="#1d2b4f"; CORAL="#e8604c"; CREAM="#f7efe2"
TYP = {"F":"Frage","U":"Übung","G":"Gemeinsam","T":"Tiefgang"}

def pips(n, col="#fff"):
    pos = {1:[(1,1)],2:[(0,0),(2,2)],3:[(0,0),(1,1),(2,2)],4:[(0,0),(2,0),(0,2),(2,2)],5:[(0,0),(2,0),(1,1),(0,2),(2,2)],6:[(0,0),(2,0),(0,1),(2,1),(0,2),(2,2)]}[n]
    c = "".join(f"<circle cx='{3+x*5}' cy='{3+y*5}' r='1.5' fill='{col}'/>" for x,y in pos)
    return f"<svg class='pips' viewBox='0 0 16 16'><rect x='0.5' y='0.5' width='15' height='15' rx='3' fill='none' stroke='{col}' stroke-width='1'/>{c}</svg>"

def fs(text, base=10.2):
    n = len(html.unescape(text.replace("<b>","").replace("</b>","")))
    if n > 260: return base-2.2
    if n > 200: return base-1.6
    if n > 150: return base-1.0
    if n > 110: return base-0.5
    return base

def card(color, kopf, rechts, typ, body, fuss="", cls=""):
    return (f"<div class='card {cls}' style='--c:{color}'><div class='ch'><span class='kn'>{kopf}</span>{rechts}</div>"
            f"<div class='typ'>{typ}</div><div class='cb'>{body}</div><div class='cf'>{fuss}<span class='brand'>Beziehungs<b>Update</b></span></div></div>")

cards = []
# Kompasskarten
for i,(key,name,col,leit,lst) in enumerate(PERSPEKTIVEN):
    for t,txt in lst:
        extra = "<span class='skip'>Darf immer übersprungen werden</span>" if t=="T" else ""
        cards.append(card(col, name, pips(i+1), TYP[t], f"<p style='font-size:{fs(txt)}pt'>{txt}</p>", extra, "t" if t=="T" else ""))
# Leitkarten der Perspektiven
for i,(key,name,col,leit,lst) in enumerate(PERSPEKTIVEN):
    cards.append(card(col, name, pips(i+1), "Leitfrage", f"<p class='leit'>{leit}</p>", "", "leitk"))
# Muster
for name,zeigt,unter,aus in MUSTER:
    body = f"<h3>{name}</h3><p class='m'><i>So zeigt es sich</i>{zeigt}</p><p class='m'><i>Darunter kann liegen</i>{unter}</p><p class='m'><i>Erster Ausstieg</i>{aus}</p>"
    cards.append(card(NAVY, "Muster", "<span class='sym'>∞</span>", "Musterkarte", body, "<span class='skip'>Jeder ordnet nur sich selbst ein</span>", "muster"))
# Szenen
for name,szene,loes in SZENEN:
    body = f"<h3>{name}</h3><p style='font-size:{fs(szene,9.4)}pt'>{szene}</p><p class='frage'>Ereignis, Bedeutung, Schutz, Schleife: Was passiert bei jedem? Welche Musterkarte passt? Und wie klänge der erste Ausstieg?</p>"
    cards.append(card("#7a4f9a", "Fremde Paare", "<span class='sym'>◎</span>", "Szene", body, f"<span class='loes kopfstand'>Lösungsidee: {loes}</span>", "szene"))
# Kamera oder Kopf
for satz,kd,hin in KAMERA:
    body = f"<p class='zitat'>„{satz}“</p><p class='frage'>Kamera oder Kopf? Zeigt gleichzeitig eure Karte.</p>"
    los = ("Kamera" if kd=="K" else "Kopf") + ". " + hin
    cards.append(card("#3c8d7e", "Kamera oder Kopf", "<span class='sym'>◉</span>", "Wahrnehmung", body, f"<span class='loes kopfstand'>{los}</span>", "kk"))
# Übersetzer
for vor,bsp in UEBERSETZER:
    body = f"<p class='zitat'>„{vor}“</p><p class='frage'>Übersetze in Gefühl, Bedürfnis und Bitte. Erst danach unten lesen.</p>"
    cards.append(card("#c8553d", "Der Übersetzer", "<span class='sym'>⇄</span>", "Vorwurf übersetzen", body, f"<span class='loes kopfstand'>Zum Beispiel: {bsp}</span>", "ueb"))
# Werkzeug x2
for wer in ("A","B"):
    for name,satz,reg in WERKZEUG:
        body = f"<h3>{name}</h3><p class='zitat'>„{satz}“</p><p class='regel'>{reg}</p>"
        cards.append(card("#2f3e66", "Werkzeug", f"<span class='sym'>{wer}</span>", "Handkarte", body, "", "werk"))
# Woche
for name,txt in WOCHE:
    body = f"<h3>{name}</h3><p style='font-size:{fs(txt,9.6)}pt'>{txt}</p>"
    cards.append(card("#b88a2b", "Bis zum nächsten Mal", "<span class='sym'>☀</span>", "Wochenkarte", body, "", "woche"))

# Neue Stapel: Funken und Ereignisse
def simple(col, head, sym, typ, name, txt, fuss=""):
    body = (f"<h3>{name}</h3>" if name else "") + f"<p style='font-size:{fs(txt,9.8)}pt'>{txt}</p>"
    return card(col, head, f"<span class='sym'>{sym}</span>", typ, body, fuss)
for n,t in GUTE: cards.append(simple("#e09a2d","Gute Nachrichten","★","Funke · Gute Nachricht",n,t,"<span class='skip'>Zuhörer zieht vorher eine Stilkarte</span>"))
for n,k,t,richtig in STILE: cards.append(card("#e09a2d","Stilkarte","★","Nur für den Zuhörer",f"<h3>{n}</h3><p class='regel' style='margin-top:0'>{k}</p><p style='font-size:{fs(t,9.6)}pt'>{t}</p>", "<span class='skip'>Danach immer als Mitfreuer antworten</span>" if not richtig else "<span class='skip'>So stärkt man Beziehungen</span>"))
for typ,n,t in NEULAND: cards.append(simple("#16a085","Neuland","✦",f"Funke · {typ}",n,t))
for n,t in BERUEHRUNG: cards.append(simple("#d9677f","Berührung","◡",f"Funke · Berührung",n,t,"<span class='skip'>Nur wenn beide Ja sagen</span>"))
for t in KENNEN: cards.append(card("#4a6fa5","Kennst du mich?","?","Funke · Ratefrage",f"<p class='zitat'>{t}</p><p class='frage'>Einer tippt, was das Gegenüber antworten würde. Daneben heißt: „Erzähl mir mehr.“</p>"))
for typ,t in GESCHICHTE: cards.append(simple("#a0704a","Unsere Geschichte","❧",("Funke · " if typ=="Erinnerung" else "")+typ,"",t))
for n,t in HUMOR: cards.append(simple("#f07f3c","Mit Augenzwinkern","☺","Funke · Augenzwinkern",n,t,"<span class='skip'>Gelacht wird über die Schleife, nie über das Gegenüber</span>"))
for n,t in EREIGNIS: cards.append(simple("#2b2d42","Ereignis","⚡","Ereignis",n,t))
for t in ABSCHLUSS: cards.append(card(CORAL,"Zum Abschluss","♥","Abschlusskarte",f"<p class='leit'>„{t}“</p><p class='frage'>Jeder beendet den Satz. Das Gegenüber sagt nur Danke.</p>"))
# Referenz
for name,inh in REFERENZ:
    cards.append(card(CORAL, "Spickzettel", "<span class='sym'>♥</span>", name, inh, "", "ref"))

def sheets(cs):
    out=[]
    for i in range(0,len(cs),9):
        chunk = cs[i:i+9]
        chunk += ["<div class='card leer'></div>"]*(9-len(chunk))
        out.append(f"<section class='page cards'><div class='grid'>{''.join(chunk)}</div><div class='cutnote'>Entlang der Linien ausschneiden · Blatt {i//9+1}</div></section>")
    return out

# Spielplan
def board():
    cx,cy,R,r = 0,0,78,30
    segs=""
    for i,(key,name,col,leit,lst) in enumerate(PERSPEKTIVEN):
        a0 = math.radians(-90 + i*60 - 30); a1 = math.radians(-90 + i*60 + 30)
        p = lambda a,rad:(rad*math.cos(a), rad*math.sin(a))
        x0,y0=p(a0,R);x1,y1=p(a1,R);x2,y2=p(a1,r);x3,y3=p(a0,r)
        segs += f"<path d='M{x0:.2f},{y0:.2f} A{R},{R} 0 0 1 {x1:.2f},{y1:.2f} L{x2:.2f},{y2:.2f} A{r},{r} 0 0 0 {x3:.2f},{y3:.2f}Z' fill='{col}' stroke='{CREAM}' stroke-width='1.6'/>"
        am = math.radians(-90+i*60); tx,ty = p(am,67); hx,hy=p(am,46)
        rot = i*60 if i*60<=90 or i*60>=270 else i*60-180
        segs += f"<text x='{tx:.1f}' y='{ty:.1f}' text-anchor='middle' dominant-baseline='middle' class='bt' transform='rotate({rot} {tx:.1f} {ty:.1f})'>{name}</text>"
        segs += f"<circle cx='{hx:.1f}' cy='{hy:.1f}' r='7.5' fill='none' stroke='#fff' stroke-width='.8' stroke-dasharray='1.6 1.2'/><text x='{hx:.1f}' y='{hy+.3:.1f}' text-anchor='middle' dominant-baseline='middle' class='bn'>{i+1}</text>"
    svg = f"<svg viewBox='-85 -85 170 170' class='kompass'>{segs}<circle r='{r-1}' fill='{NAVY}'/><image href='{LOGO}' x='-27' y='-27' width='54' height='54' clip-path='circle(27px)'/></svg>"
    felder = ""
    for n in range(9):
        lab = "Start" if n==0 else ("Schleife" if n==8 else str(n))
        felder += f"<div class='feld{' end' if n==8 else ''}{' start' if n==0 else ''}'>{lab}</div>"
    return f"""<section class='page board'>
 <h2>Der Spielplan</h2>
 <p class='sub'>Legt die Kompasskarten nach Farben neben die Felder. Herzchips kommen in die gestrichelten Kreise.</p>
 {svg}
 <div class='leiste-t'>Die Schleifenleiste <span>Nach jeder vollen Runde rückt der Marker ein Feld vor.</span></div>
 <div class='leiste'>{felder}</div>
 <div class='legende'><div><b>Schleife zurück</b> Muster bei sich selbst benennen · Werkzeug „Danke“, „Mein Anteil“, „Hab ich dich richtig verstanden?“ · Tiefgangkarte gemeinsam geschafft · jeder zweite Funke</div><div><b>Schleife vor</b> Nach jeder vollen Runde · jede dritte übersprungene Karte außer Tiefgang</div></div>
</section>"""

def tokens():
    herz = "<svg viewBox='0 0 24 22'><path d='M12 21 C5 15 1 11 1 6.5 1 3.4 3.4 1 6.4 1 8.6 1 10.6 2.3 12 4.2 13.4 2.3 15.4 1 17.6 1 20.6 1 23 3.4 23 6.5 23 11 19 15 12 21Z' fill='#e8604c'/></svg>"
    herzen = "".join(f"<div class='tok herz'>{herz}</div>" for _ in range(18))
    marker = "<div class='tok marker'><span>∞</span>Schleife</div>"*2
    rede = ("<div class='tok rede'>"+herz+"<span>Rederecht</span></div>")*2
    kk = "".join(f"<div class='vote k'><b>Kamera</b><span>Das kann man sehen oder hören.</span></div><div class='vote d'><b>Kopf</b><span>Das ist eine Deutung.</span></div>" for _ in range(2))
    pause = "".join(f"<div class='pausek'><b>Unsere Pausenvereinbarung</b><span>Unser Zeichen: ______________________</span><span>Längste Pause: _______ Minuten</span><span>Wer Pause nimmt, sagt, wann er wiederkommt.</span></div>" for _ in range(2))
    return f"""<section class='page tokens'>
 <h2>Herzchips, Marker und Stimmkarten</h2>
 <p class='sub'>Auf festes Papier drucken und ausschneiden. Wer mag, nimmt stattdessen Knöpfe, Münzen oder Gummibärchen.</p>
 <h4>Herzchips</h4><div class='tokrow'>{herzen}</div>
 <h4>Schleifenmarker und Rederecht-Herz</h4><div class='tokrow'>{marker}{rede}</div>
 <h4>Stimmkarten für „Kamera oder Kopf“ (je Person ein Paar)</h4><div class='tokrow'>{kk}</div>
 <h4>Pausenkarten (für die Übung „Pausenvereinbarung“)</h4><div class='tokrow'>{pause}</div>
 <p class='sub'>Außerdem braucht ihr einen normalen Würfel, Stifte und eine Uhr oder einen Handywecker.</p>
</section>"""

ws = []
def lines(n): return "<div class='lin'></div>"*n
ws.append(f"""<section class='page ws'><div class='wsh'><img src='{LOGO}'><div><h2>Arbeitsblatt: Unsere Schleife</h2><p>Für den Musterdetektiv. Jeder füllt seine Spalte aus, dann legt ihr die Blätter nebeneinander.</p></div></div>
<table class='schl'><tr><th></th><th>Ich</th><th>Du</th></tr>
<tr><td><b>Ereignis</b><span>Was passiert, das die Kamera sehen kann?</span></td><td>{lines(3)}</td><td>{lines(3)}</td></tr>
<tr><td><b>Bedeutung</b><span>Was sagt mein Kopf dazu? Welche Angst wird wach?</span></td><td>{lines(3)}</td><td>{lines(3)}</td></tr>
<tr><td><b>Schutz</b><span>Was tue ich dann, um mich zu schützen?</span></td><td>{lines(3)}</td><td>{lines(3)}</td></tr>
<tr><td><b>Schleife</b><span>Wie bestätigt die Reaktion des Gegenübers meine Angst?</span></td><td>{lines(3)}</td><td>{lines(3)}</td></tr>
<tr><td><b>Frühes Zeichen</b><span>Woran merke ich, dass wir hineinrutschen?</span></td><td>{lines(2)}</td><td>{lines(2)}</td></tr>
<tr><td><b>Ausstieg</b><span>Was mache ich beim nächsten Mal als Erstes anders?</span></td><td>{lines(2)}</td><td>{lines(2)}</td></tr></table>
<p class='merk'>Unsere Schleife heißt: ____________________________________ &nbsp; Sie ist der Gegner, nicht einer von uns.</p></section>""")
ws.append(f"""<section class='page ws'><div class='wsh'><img src='{LOGO}'><div><h2>Arbeitsblatt: Die Anpassungsbilanz</h2><p>Jeder füllt sein eigenes Blatt aus. Danach erzählt ihr euch je ein Beispiel aus der mittleren Spalte. Das Gegenüber hört nur zu.</p></div></div>
<table class='bil'><tr><th style='--c:#4f9a5e'>Gern<span>Das passe ich an, ohne dass es mich etwas kostet.</span></th><th style='--c:#d4932b'>Mit Preis<span>Das mache ich, aber es kostet mich spürbar etwas.</span></th><th style='--c:#c8553d'>Zu viel<span>Das kann ich auf Dauer nicht tragen.</span></th></tr>
<tr><td>{lines(14)}</td><td>{lines(14)}</td><td>{lines(14)}</td></tr></table>
<h4>Wunsch, Bitte oder Grenze?</h4><p class='hint'>Nimm einen Punkt aus „Mit Preis“ oder „Zu viel“ und formuliere ihn passend.</p>
<p class='satz'><b>Mein Wunsch:</b> Ich fände schön, wenn … {lines(1)}</p><p class='satz'><b>Meine Bitte:</b> Würdest du …? {lines(1)}</p><p class='satz'><b>Meine Grenze:</b> Ich werde …, wenn … {lines(1)}</p></section>""")
ws.append(f"""<section class='page ws'><div class='wsh'><img src='{LOGO}'><div><h2>Arbeitsblatt: Der 6-Wochen-Kompass</h2><p>Ein Muster, sechs Wochen, ein Plan. Füllt es gemeinsam aus und hängt es irgendwo hin, wo ihr es seht.</p></div></div>
<table class='plan'>
<tr><td><b>Unser Muster</b></td><td>{lines(2)}</td></tr><tr><td><b>Unser Ziel</b><span>Woran würden wir merken, dass es besser ist?</span></td><td>{lines(2)}</td></tr>
<tr><td><b>Mein Anteil</b></td><td>{lines(2)}</td></tr><tr><td><b>Dein Anteil</b></td><td>{lines(2)}</td></tr>
<tr><td><b>Frühes Zeichen</b></td><td>{lines(2)}</td></tr><tr><td><b>Rückfallplan</b><span>Was tun wir, wenn es wieder passiert?</span></td><td>{lines(2)}</td></tr>
<tr><td><b>Zwischenstopp</b><span>Datum für den gemeinsamen Blick</span></td><td>{lines(1)}</td></tr></table>
<h4>Wochenblick</h4><table class='wochen'><tr><th>Woche</th><th>Häufiger oder seltener?</th><th>Heftiger oder milder?</th><th>Schneller wieder heraus?</th><th>Was hat geholfen?</th></tr>{''.join(f"<tr><td>{w}</td><td></td><td></td><td></td><td></td></tr>" for w in range(1,7))}</table></section>""")
ws.append(f"""<section class='page ws'><div class='wsh'><img src='{LOGO}'><div><h2>Der 12-Monats-Brief</h2><p>Schreibt jeder einen Brief an euch beide, so als wäre ein Jahr vergangen und es wäre gut gelaufen. Steckt ihn in einen Umschlag und schreibt das Datum in einem Jahr darauf.</p></div></div>
<p class='hint'>Ideen: Was haben wir uns in diesem Jahr angewöhnt? Welches Gespräch ist leichter geworden? Welcher Moment war besonders schön? Was habe ich an dir neu entdeckt? Was habe ich für mich behalten, das mir gutgetan hat?</p>
<p class='brief'>Liebe(r) ______________________, &nbsp; heute ist der ______________________</p>{lines(22)}<p class='brief r'>Dein(e) ______________________</p></section>""")


ws.append(f"""<section class='page ws'><div class='wsh'><img src='{LOGO}'><div><h2>Bewunderungs-Bingo</h2><p>Jeder bekommt ein Blatt und kreuzt im Lauf der Woche an, was er beim Gegenüber bemerkt. Am Ende erzählt ihr zu jedem Kreuz das Beispiel. Das Gegenüber sagt nur Danke.</p></div></div>
<p class='satz'><b>Mein Name:</b> ______________________ &nbsp; <b>Woche ab:</b> ______________</p><h4>Du …</h4>
<div class='bingo'>{''.join(f"<div>{t}</div>" for t in BINGO)}</div></section>""")
ws.append(f"""<section class='page ws'><div class='wsh'><img src='{LOGO}'><div><h2>Die Saison: sechs Wochen</h2><p>Jede Woche ein Thema aus dem Buch, ein Spielvorschlag, drei Fragen und ein Wenn-dann-Plan. Ihr entscheidet, wann eine Woche geschafft ist.</p></div></div>
<table class='saison'>{''.join(f"<tr><td><b>Woche {i+1}</b><br>{w[0]}<span>{w[1]}</span></td><td>{w[2]}<span class='sv'>Spielvorschlag: {w[4]}</span><span class='sq'>{' · '.join(w[5])}</span><div class='lin'></div><span class='wd'>Wenn ____________________, dann ____________________ &nbsp; ☐ geschafft</span></td></tr>" for i,w in enumerate(SAISON))}</table></section>""")
ws.append(f"""<section class='page ws'><div class='wsh'><img src='{LOGO}'><div><h2>Der Beziehungscheck</h2><p>Alle zwei Wochen füllt jeder für sich aus, von 0 (gar nicht) bis 6 (sehr). Kein Test, keine Diagnose: Die Zahlen machen eine Entwicklung sichtbar. Sprecht über die Frage, bei der ihr am weitesten auseinanderliegt. Neugierig, ohne zu verteidigen.</p></div></div>
<table class='wochen'><tr><th>Datum</th>{''.join(f"<th>{q}</th>" for q in CHECK)}<th>Summe</th></tr>{''.join("<tr><td></td><td></td><td></td><td></td><td></td><td></td></tr>" for _ in range(12))}</table>
<p class='hint' style='margin-top:6mm'>Tragt in jede Zelle beide Werte ein, zum Beispiel „5 / 4“. Bleiben die Werte über längere Zeit niedrig, ist eine Paarberatung eine gute Idee.</p></section>""")

cover = f"""<section class='page cover'>
 <div class='ctop'><img src='{LOGO}' class='clogo'></div>
 <div class='cmid'><div class='kicker'>Das Spiel zum Buch · Version 2</div><h1>Liebst du<br>mich noch?</h1><div class='csub'>Ein Kompass-Spiel für Paare, die wieder ins Gespräch und in die Nähe finden wollen</div></div>
 <div class='crose'>{''.join(f"<span style='background:{p[2]}'>{p[1]}</span>" for p in PERSPEKTIVEN)}</div>
 <div class='cbot'>Für 2 Personen · ab 15 Minuten · kooperativ: ihr spielt gemeinsam gegen die Schleife<br><span>Holger · BeziehungsUpdate</span></div>
</section>"""

def regel(title, inhalt, nr):
    return f"<section class='page rules'><div class='rh'><img src='{LOGO}'><span>Spielanleitung</span><span class='nr'>{nr}</span></div><h2>{title}</h2>{inhalt}</section>"

R1 = """<div class='cols'><div>
<h3>Worum es geht</h3>
<p>Dieses Spiel übersetzt die Gedanken aus „Liebst du mich noch?“ in etwas, das ihr gemeinsam am Tisch tun könnt. Ihr spielt nicht gegeneinander. Euer Gegner ist die Schleife: das Muster, in das ihr als Paar immer wieder rutscht, obwohl keiner von euch das will.</p>
<p>Im Buch schaut ihr mit sechs Perspektiven auf eure Beziehung. Jede hat eine Farbe und eine Würfelzahl.</p>
<table class='pers'>""" + "".join(f"<tr><td><span class='dot' style='background:{p[2]}'>{i+1}</span></td><td><b>{p[1]}</b><br>{p[3]}</td></tr>" for i,p in enumerate(PERSPEKTIVEN)) + """</table>
</div><div>
<h3>Was im Spiel steckt</h3>
<p><b>72 Kompasskarten</b>, zwölf pro Perspektive. Es gibt vier Sorten: Fragen, Übungen, Gemeinsam-Karten und Tiefgangkarten. Tiefgang darf immer übersprungen werden.</p>
<p><b>6 Leitkarten</b> mit der Kernfrage jeder Perspektive.</p>
<p><b>16 Musterkarten</b> beschreiben typische Schleifen: wie sie sich zeigen, was darunter liegen kann und wie ein erster Ausstieg aussieht.</p>
<p><b>8 Szenenkarten „Fremde Paare“</b>. An anderen erkennt man Muster leichter als bei sich selbst.</p>
<p><b>16 Karten „Kamera oder Kopf“</b> trainieren den Unterschied zwischen Beobachtung und Deutung.</p>
<p><b>12 Übersetzerkarten</b> machen aus Vorwürfen Gefühle, Bedürfnisse und Bitten.</p>
<p><b>16 Werkzeugkarten</b>, ein Satz für jeden von euch.</p>
<p><b>8 Wochenkarten</b> für die Zeit zwischen zwei Spielabenden.</p>
<p><b>82 Funkenkarten</b> für Leichtigkeit: Gute Nachrichten mit Stilkarten, Neuland, Berührung, Kennst du mich?, Unsere Geschichte und Mit Augenzwinkern. Dazu <b>12 Ereignisse</b> und <b>6 Abschlusskarten</b>.</p>
<p><b>6 Spickzettel</b>, dazu Spielplan, Herzchips, Marker, Stimmkarten und sieben Arbeitsblätter.</p>
<p>Ihr braucht noch einen Würfel und Stifte.</p>
<h3>Basteln</h3>
<p>Druckt die Kartenbögen einseitig auf festes Papier (160 bis 250 g) und schneidet entlang der Linien. Die Arbeitsblätter druckt ihr auf normales Papier, so oft ihr wollt.</p>
</div></div>"""

R2 = """<div class='cols'><div>
<h3>Spielweise 1: Der Kompassabend</h3>
<p class='meta'>Grundspiel · 30 bis 60 Minuten</p>
<p><b>Aufbau.</b> Legt den Spielplan in die Mitte und die Kompasskarten nach Farbe gemischt und verdeckt daneben. Der Schleifenmarker kommt auf „Start“. Jeder nimmt seinen Satz Werkzeugkarten offen vor sich. Die Spickzettel liegen griffbereit.</p>
<p><b>Ziel.</b> Ihr wollt gemeinsam auf alle sechs Felder des Kompasses ein Herz legen, bevor die Schleife das letzte Feld erreicht.</p>
<p><b>Ein Zug.</b> Wer dran ist, würfelt und zieht eine Karte der passenden Farbe. Liegt dort schon ein Herz, wählt ihr eine Farbe ohne Herz. Dann kommt es auf die Kartensorte an:</p>
<p><b>Frage.</b> Wer gezogen hat, antwortet. Das Gegenüber fasst die Antwort in ein, zwei Sätzen zusammen. Fühlt sich die erste Person richtig verstanden, kommt ein Herz auf das Feld. Wenn nicht, darf sie ergänzen und das Gegenüber versucht es noch einmal.</p>
<p><b>Übung und Gemeinsam.</b> Ihr macht sie zusammen. Danach kommt ein Herz auf das Feld.</p>
<p><b>Tiefgang.</b> Nur wenn ihr beide nickt. Wer antwortet, bekommt kein Urteil, nur ein Danke. Herz aufs Feld, und die Schleife geht ein Feld zurück.</p>
<p><b>Weiter.</b> Jede Karte darf ohne Begründung zurück unter den Stapel. Dann zieht ihr eine neue. Tiefgang ist immer frei. Bei den anderen Karten rückt die Schleife bei jeder dritten zurückgelegten Karte ein Feld vor, denn Ausweichen nährt sie.</p>
<p>Danach ist das Gegenüber dran. Wenn ihr beide einmal dran wart, rückt die Schleife ein Feld vor. So ist der Alltag: Wenn man nichts tut, holt er einen ein.</p>
</div><div>
<h3>Die Schleife bewegen</h3>
<p>Wer bei sich selbst ein Muster bemerkt und es laut sagt, schiebt die Schleife ein Feld zurück. Zum Beispiel: „Ich merke, ich verteidige mich gerade.“ Oder: „Ich glaube, ich wollte gerade lösen statt zuhören.“</p>
<p>Muster ordnet jeder nur bei sich selbst ein. „Du machst schon wieder …“ ist genau der Satz, von dem die Schleife lebt. Wer ihn trotzdem sagt, nimmt ihn zurück und übersetzt ihn mit einer Übersetzerkarte.</p>
<p>Die Werkzeugkarten „Danke“, „Mein Anteil“ und „Hab ich dich richtig verstanden?“ schieben sie ebenfalls ein Feld zurück. Jede Werkzeugkarte gilt einmal pro Spiel, danach wird sie umgedreht. „Pause“ und „Stopp“ dürft ihr so oft spielen, wie ihr sie braucht.</p>
<h3>Spielende</h3>
<p><b>Sechs Herzen liegen.</b> Ihr habt gewonnen. Zieht beide eine Wochenkarte und sucht euch eine davon für die nächsten Tage aus.</p>
<p><b>Die Schleife erreicht das letzte Feld.</b> Das ist kein Drama, nur ein Hinweis. Breitet die Musterkarten aus und wählt gemeinsam die, die euch heute gebremst hat. Dann zieht ihr ebenfalls eine Wochenkarte.</p>
<p><b>Jemand spielt „Stopp“.</b> Dann ist Schluss, ohne Diskussion. Bedankt euch fürs Mitspielen.</p>
<h3>Varianten</h3>
<p><b>Längerer Abend:</b> zwei Herzen pro Feld.</p>
<p><b>Im Schuh des Gegenübers:</b> Bei Fragekarten antwortet nicht die ziehende Person, sondern ihr Gegenüber, so wie es die ziehende Person einschätzt. Danach sagt die gemeinte Person, wie nah das dran war, auf einer Skala von 1 bis 10, und erzählt, was gefehlt hat.</p>
<p><b>Leitkarten-Start:</b> Legt die sechs Leitkarten aus. Jeder legt ein Herz auf die Perspektive, die ihm gerade am wichtigsten ist. Beginnt dort.</p>
</div></div>"""

R3 = """<div class='cols'><div>
<h3>Spielweise 2: Der Musterdetektiv</h3>
<p class='meta'>Muster bei anderen und bei sich erkennen · 30 bis 45 Minuten</p>
<p><b>1. Aufwärmen: Kamera oder Kopf.</b> Jeder hat zwei Stimmkarten. Einer liest den Satz einer Karte vor. Auf drei zeigt ihr gleichzeitig „Kamera“ oder „Kopf“. Die Kamera nimmt nur auf, was man sehen oder hören kann. Der Kopf fügt eine Deutung hinzu. Lest danach die kopfstehende Auflösung. Ist es eine Deutung, formuliert ihr den Satz gemeinsam als Kamera-Satz. Spielt fünf bis acht Karten.</p>
<p><b>2. Fremde Paare.</b> Legt die Musterkarten offen aus. Einer liest eine Szenenkarte vor. Jeder tippt still auf eine Musterkarte. Dann geht ihr die vier Ebenen durch: Was ist das Ereignis? Welche Bedeutung gibt jeder der beiden ihm? Wie schützt sich jeder? Wie schließt sich die Schleife? Zum Schluss erfindet ihr einen Satz, mit dem einer der beiden hätte aussteigen können. Die Lösungsidee unten auf der Karte ist ein Vorschlag, es gibt mehrere richtige Antworten.</p>
<p><b>3. Selbstblick.</b> Jeder sucht sich verdeckt die Musterkarte, die am meisten zu ihm selbst passt. Nicht zum Gegenüber. Gleichzeitig umdrehen. Jeder erzählt ein Beispiel. Das Gegenüber darf nur nachfragen, nicht bestätigen.</p>
<p><b>Tipprunde für Mutige:</b> Bevor ihr umdreht, tippt jeder, welche Karte das Gegenüber für sich gewählt hat. Ein Treffer bedeutet nicht, dass ihr euch durchschaut. Er bedeutet, dass ihr euch gut beobachtet.</p>
<p><b>4. Unsere Schleife.</b> Wählt gemeinsam die Karte, die eure gemeinsame Schleife am besten beschreibt, und füllt das Arbeitsblatt „Unsere Schleife“ aus. Gebt ihr einen Namen. Paare, die ihre Schleife „die Waschmaschine“ oder „Ping-Pong“ nennen, lachen im nächsten Streit oft früher.</p>
</div><div>
<h3>Spielweise 3: Die Nähe-Runde</h3>
<p class='meta'>Für zwischendurch · 15 Minuten, ohne Spielplan</p>
<p>Mischt alle Gemeinsam-Karten und die Karten der Perspektive Lebendigkeit. Zieht abwechselnd, bis der Wecker klingelt. Am Ende sagt jeder einen Satz: „Heute habe ich an dir gemocht, dass …“</p>
<p>Diese Runde eignet sich gut für Abende, an denen für ein langes Gespräch keine Kraft ist. Gerade dann zählt der kleine Kontakt.</p>
<h3>Spielweise 4: Reparatur nach dem Streit</h3>
<p class='meta'>Frühestens ein paar Stunden danach · 20 Minuten</p>
<p>Wer den Bruch verursacht hat, nimmt den Spickzettel „Reparatur in fünf Schritten“ und geht ihn laut durch. Das Gegenüber hat das Rederecht-Herz in der Hand und darf jederzeit sagen, was fehlt. Am Ende prüft ihr eure neue Vereinbarung mit dem Spickzettel „Prüfen, bevor ihr etwas vereinbart“.</p>
<p>Haben beide einen Anteil, macht ihr zwei Durchgänge. Wer anfängt, ist egal. Wer anfängt, macht es dem Gegenüber meist leichter.</p>
<h3>Wochenkarten</h3>
<p>Am Ende jedes Spielabends wählt ihr eine Wochenkarte. Legt sie sichtbar hin, zum Beispiel an den Kühlschrank. Beim nächsten Spiel beginnt ihr mit der Frage: Was haben wir mit der Wochenkarte erlebt?</p>
</div></div>"""

R4 = """<div class='cols'><div>
<h3>Spielweise 5: Das schwierige Gespräch</h3>
<p class='meta'>Gesprächstraining · 30 bis 40 Minuten</p>
<p>Diese Spielweise ist für ein echtes Thema gedacht, das euch beschäftigt. Sie gibt dem Gespräch einen festen Rahmen, damit es nicht in die gewohnte Schleife kippt.</p>
<p><b>0. Sicherheit klären.</b> Fragt euch zuerst: Fühlen wir uns beide sicher genug, offen zu sprechen, ohne Angst vor Abwertung, Drohung oder Gewalt? Wenn einer zögert, spielt heute etwas Leichtes oder holt euch Unterstützung.</p>
<p><b>1. Thema wählen.</b> Nehmt den Spickzettel „Die Ampel“. Für das Training eignen sich Themen, die Aufmerksamkeit brauchen. Ein schwerwiegendes Thema gehört nicht in ein Spiel.</p>
<p><b>2. Rahmen setzen.</b> Stellt einen Wecker auf 30 Minuten. Jeder hat seine Werkzeugkarten auf der Hand. Legt den Spickzettel „Gesprächsregeln“ in die Mitte.</p>
<p><b>3. Aufwärmen.</b> Jeder zieht eine Übersetzerkarte und übersetzt den Vorwurf. Das stellt den Kopf auf die richtige Sprache ein.</p>
<p><b>4. Erste Runde, fünf Minuten.</b> Wer das Thema mitbringt, hält das Rederecht-Herz und spricht in vier Schritten: Was ist passiert, so wie die Kamera es sieht? Was habe ich gefühlt? Was bedeutet es für mich? Worum bitte ich? Die Satzanfänge auf dem Spickzettel helfen.</p>
<p>Das Gegenüber hört zu und antwortet dann in drei Sätzen: „Ich habe gehört …“, „Das ergibt Sinn, weil …“, „Ich kann mir vorstellen, dass du dich … fühlst.“ Zustimmen ist nicht nötig. Verstehen reicht.</p>
</div><div>
<p><b>5. Zweite Runde, fünf Minuten.</b> Das Herz wechselt. Jetzt erzählt das Gegenüber, wie es die Situation erlebt hat, nach denselben vier Schritten.</p>
<p><b>6. Das Muster suchen.</b> Legt die Musterkarten aus. Welches Muster läuft bei diesem Thema ab? Wer seinen eigenen Anteil benennt, macht den ersten Schritt aus der Schleife.</p>
<p><b>7. Eine kleine Vereinbarung.</b> Klein ist besser als groß. Prüft sie mit dem Spickzettel „Prüfen, bevor ihr etwas vereinbart“ und legt fest, wann ihr wieder darauf schaut.</p>
<p><b>8. Abschluss.</b> Jeder spielt seine Karte „Danke“, egal wie das Gespräch gelaufen ist. Ihr habt es versucht.</p>
<h3>Wenn es heiß wird</h3>
<p>Wenn der Puls hochgeht, die Stimme lauter wird oder einer nur noch weg will, ist der Körper im Schutzmodus. Dann hilft kein Argument mehr. Spielt die Karte „Pause“, nennt eine Rückkehrzeit und geht auseinander. Macht in der Pause etwas Beruhigendes, keine Gedankenkreise über das nächste Argument. Mindestens 20 Minuten, höchstens 24 Stunden.</p>
<p>„Stopp“ beendet das Gespräch für heute. Das ist kein Scheitern. Ein Gespräch, das ihr vertagt, ist besser als eines, das ihr beide bereut.</p>
</div></div>
<div class='safe'><b>Wichtig.</b> Dieses Spiel ersetzt keine Paarberatung und keine Therapie. Es eignet sich für Paare, die sich grundsätzlich sicher miteinander fühlen. Wenn in eurer Beziehung Gewalt, Drohungen, Kontrolle oder Angst vor dem Partner eine Rolle spielen, legt das Spiel weg und holt euch Unterstützung. Hilfetelefon Gewalt gegen Frauen: 116 016. Hilfetelefon Gewalt an Männern: 0800 1239900. Telefonseelsorge: 0800 111 0 111. Alle rund um die Uhr erreichbar, kostenlos und anonym. Für Paargespräche mit Begleitung helfen Ehe-, Familien- und Lebensberatungsstellen in eurer Nähe.</div>"""

R5 = """<div class='cols'><div>
<h3>Ein paar Hinweise für gute Abende</h3>
<p>Spielt nicht direkt nach einem Streit, außer die Reparatur. Wer noch kocht, hört schlecht zu.</p>
<p>Handys gehören in einen anderen Raum. Der Wecker darf bleiben.</p>
<p>Es gibt keine falschen Antworten. Es gibt nur Antworten, die man zu früh bewertet. Wenn euch etwas überrascht, fragt nach, bevor ihr reagiert: „Erzähl mir mehr.“</p>
<p>Wer eine Karte überspringt, verrät damit nichts. Manchmal ist eine Frage einfach gerade nicht dran.</p>
<p>Notiert euch, was euch auffällt. Ein kleines Heft für euer Spiel lohnt sich: Welche Karte hat etwas geöffnet? Welches Muster taucht immer wieder auf?</p>
<p>Wiederholt das Spiel ruhig. Dieselbe Frage bekommt nach drei Monaten oft eine andere Antwort, und gerade das ist interessant.</p>
</div><div>
<h3>Eigene Karten</h3>
<p>Auf den letzten Kartenbogen könnt ihr eigene Fragen schreiben. Gute eigene Fragen sind offen, konkret und freundlich. Statt „Warum machst du nie …?“ lieber „Was würde dir helfen, öfter …?“</p>
<h3>Woher die Übungen kommen</h3>
<p>Das Spiel baut auf dem Buch „Liebst du mich noch?“ auf: auf den sechs Perspektiven des Beziehungskompasses, auf dem Weg vom Ereignis über die Bedeutung und den Schutz zur Schleife, auf Reparatur, Anpassungsbilanz, Musterblick und dem 6-Wochen-Kompass.</p>
<p>Dazu kommen bewährte Übungen aus der Paarberatung: das Spiegeln, Verstehen und Einfühlen aus dem Zwiegespräch, der weiche Gesprächsstart, die Unterscheidung von Beobachtung und Bewertung aus der gewaltfreien Kommunikation, die Pausenregel bei emotionaler Überflutung und die Aufmerksamkeit für kleine Einladungen zur Nähe, wie sie die Paarforschung beschreibt.</p>
</div></div>"""

NOTFALL = """<div class='cols'><div>
<h3>Schritt 1: Stopp</h3>
<p>Wenn der Puls hoch ist, kann niemand gut zuhören. Das ist Körperchemie, kein Charakterfehler. Wer es zuerst merkt, sagt: „Ich brauche eine Pause. Ich komme um … Uhr zurück.“ Mindestens 20 Minuten, höchstens bis morgen. Dann geht jeder in einen anderen Raum.</p>
<h3>Schritt 2: Runterkommen</h3>
<p>Atmet vier Sekunden ein und sechs Sekunden aus, zehnmal. Trinkt etwas, geht kurz raus, hört Musik. Grübelt nicht über das nächste Argument, denn das hält den Alarm am Laufen.</p>
<h3>Schritt 3: Wieder zueinander</h3>
<p>Wer zurückkommt, beginnt mit einem Satz von der Karte „Sätze zum Wiedereinstieg“. Wer anfängt, macht es dem anderen leichter.</p>
<h3>Schritt 4: Entscheiden</h3>
<p>Jetzt in Ruhe reden mit dem Gesprächstraining, eine Reparatur, oder ein fester Termin für später. Das Thema muss nicht heute gelöst werden.</p>
</div><div>
<h3>Sätze zum Wiedereinstieg</h3>
""" + "".join(f"<p>„{x}“</p>" for x in REPSAETZE) + """
<div class='safe'><b>Wenn jemand Angst hat oder bedroht wird:</b> Raum verlassen und Hilfe holen. Notruf 110. Hilfetelefon Gewalt gegen Frauen 116 016. Hilfetelefon Gewalt an Männern 0800 1239900. Telefonseelsorge 0800 111 0 111.</div>
</div></div>"""
import qrcode, qrcode.image.svg, io
BASE = "https://events78.github.io/liebst-du-mich-noch-spiel-v2/"
def qr(url):
    img = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, box_size=10, border=1)
    b = io.BytesIO(); img.save(b); return b.getvalue().decode().split("?>",1)[-1]
QRPAGE = f"""<section class='page qrp'><div class='rh'><img src='{LOGO}'><span>Für das Buch</span></div><h2>QR-Codes zu den Kapiteln</h2>
<p class='sub'>Jeder Code öffnet die Online-Version mit passenden Karten zum Kapitel. Ausschneiden oder direkt ins Buchlayout übernehmen. Startseite: {BASE}</p>
<div class='qrg'><div class='qrc main'>{qr(BASE)}<b>Das Spiel</b><span>Startseite</span></div>""" + "".join(f"<div class='qrc'>{qr(BASE+'#kapitel-'+str(i+1))}<b>Kapitel {i+1}</b><span>{k[0]}</span></div>" for i,k in enumerate(KAPITEL)) + "</div></section>"
R6 = """<div class='cols'><div>
<h3>Funken: Leichtigkeit im Kompassabend</h3>
<p class='meta'>Für alle Spielweisen mit dem Spielplan</p>
<p>Mischt die Funkenstapel getrennt: Gute Nachrichten, Neuland (nur „Am Tisch“), Berührung, Kennst du mich?, Unsere Geschichte (nur Erinnerungen) und Mit Augenzwinkern. Legt sie neben den Spielplan.</p>
<p><b>Intensität wählen.</b> Vor dem Spiel entscheidet ihr. Leicht: Die Tiefgangkarten bleiben im Karton, nach jeder Karte kommt ein Funke. Mittel: Nach jeder Übung und jeder Tiefgangkarte kommt ein Funke. Tief: Funken nur nach Tiefgang.</p>
<p><b>Funkenrunde.</b> Wer als Nächstes dran ist, zieht vor dem Würfeln eine Karte von einem beliebigen Funkenstapel. Bei jedem zweiten gespielten Funken geht die Schleife ein Feld zurück.</p>
<p><b>Gute Nachrichten.</b> Wer zuhört, zieht vorher verdeckt eine der drei falschen Stilkarten und antwortet erst übertrieben in diesem Stil. Danach antwortet er als Mitfreuer, mit drei echten Nachfragen.</p>
<p><b>Ereignisse.</b> Würfelt jemand eine Sechs, zieht er vorher eine Ereigniskarte und führt sie aus. „Glücksfund“ schiebt die Schleife zurück, „Rückenwind“ bringt ein Herz.</p>
<p><b>Abschluss.</b> Jeder Abend endet mit einer Abschlusskarte, egal ob ihr gewonnen habt.</p>
<h3>Wie gut kennst du mich?</h3>
<p class='meta'>Ratespiel · 15 bis 30 Minuten</p>
<p>Einer liest eine Ratefrage über sich vor und schreibt seine Antwort verdeckt auf einen Zettel. Das Gegenüber tippt laut. Treffer bringt einen gemeinsamen Punkt, nah dran einen halben. Bei einem Fehltipp gilt: „Erzähl mir mehr.“ Der Ratende stellt zwei Nachfragen. Dann wird getauscht.</p>
</div><div>
<h3>Der Fünf-Minuten-Abend</h3>
<p>Jeder erzählt eine gute Nachricht, das Gegenüber antwortet als Mitfreuer. Dann eine Neuland- oder Berührungskarte. Zum Schluss sagt jeder: „Danke, dass du heute …“</p>
<h3>Das Stressgespräch</h3>
<p class='meta'>Stress von außen gemeinsam auffangen · 25 Minuten</p>
<p>Jeder erzählt etwa zehn Minuten von einer Belastung außerhalb der Beziehung. Wer zuhört, stellt sich auf seine Seite und gibt nur Ratschläge, wenn er gefragt wird. Danach fragt er: „Was brauchst du jetzt von mir? Zuhören, Ablenkung, Hilfe, eine Umarmung, Zeit für dich?“ Am Ende überlegt jeder, was er dem Gegenüber in dieser Woche abnehmen kann.</p>
<h3>Spaziergang</h3>
<p>Nehmt fünf Frage- und Ratekarten mit nach draußen. Nebeneinander zu gehen macht ernste Themen für viele leichter.</p>
<h3>Dranbleiben</h3>
<p>Die Saison führt euch sechs Wochen durch Themen aus dem Buch. Das Bewunderungs-Bingo schärft den Blick für das Gute. Der Beziehungscheck macht eure Entwicklung sichtbar. Alle drei findet ihr als Arbeitsblätter hinten im Heft. Wochenkarten bekommen ab jetzt immer einen Wenn-dann-Plan: „Wenn wir nach Hause kommen, dann begrüßen wir uns, bevor einer aufs Handy schaut.“</p>
</div></div>"""

eigene = []
for i in range(9):
    col = ["#2a9d8f","#5b6bd6","#d4932b","#4f9a5e","#3a95c9","#e8604c","#1d2b4f","#7a4f9a","#b88a2b"][i]
    eigene.append(card(col, "Eigene Karte", "<span class='sym'>✎</span>", "Unsere Frage", "<div class='lin'></div>"*6))

CSS = fonts + f"""
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Jakarta,sans-serif;color:{NAVY};-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff}}
h1,h2,h3,h4{{font-family:Fraunces,serif;font-weight:600}}
/* cover */
.cover{{background:linear-gradient(160deg,#1d2b4f 0%,#2d2f5e 55%,#5a3d7a 100%);color:{CREAM};display:flex;flex-direction:column;align-items:center;padding:24mm 20mm 18mm}}
.clogo{{width:62mm;height:62mm;border-radius:50%}}
.cmid{{text-align:center;margin-top:14mm}}
.kicker{{text-transform:uppercase;letter-spacing:.25em;font-size:10pt;color:{CORAL};font-weight:700}}
.cover h1{{font-size:50pt;line-height:1.02;margin:5mm 0 6mm;color:#fff}}
.csub{{font-family:Fraunces;font-style:italic;font-weight:500;font-size:15pt;max-width:140mm;line-height:1.35}}
.crose{{display:flex;flex-wrap:wrap;gap:3mm;justify-content:center;margin-top:16mm;max-width:150mm}}
.crose span{{padding:2mm 4.5mm;border-radius:20mm;color:#fff;font-weight:700;font-size:10pt}}
.cbot{{margin-top:auto;text-align:center;font-size:10pt;line-height:1.7;opacity:.9}}
.cbot span{{font-weight:700;color:{CORAL}}}
/* rules */
.rules{{padding:14mm 15mm 12mm;background:linear-gradient(180deg,#fbf6ee,#f4ebdd)}}
.rh{{display:flex;align-items:center;gap:3mm;font-size:8.5pt;text-transform:uppercase;letter-spacing:.18em;font-weight:700;color:#8a8f9e;margin-bottom:4mm}}
.rh img{{width:9mm;height:9mm;border-radius:50%}}
.rh .nr{{margin-left:auto}}
.rules h2{{font-size:24pt;margin-bottom:5mm;color:{NAVY}}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:8mm}}
.rules h3{{font-size:13pt;color:{CORAL};margin:3.5mm 0 1.6mm}}
.rules h3:first-child{{margin-top:0}}
.rules p{{font-size:9.1pt;line-height:1.45;margin-bottom:2mm}}
.meta{{font-size:8.5pt!important;font-weight:700;color:#8a8f9e;text-transform:uppercase;letter-spacing:.06em}}
.pers{{border-collapse:collapse;margin-top:2mm}}
.pers td{{font-size:8.8pt;line-height:1.35;padding:1.6mm 2mm 1.6mm 0;vertical-align:top}}
.dot{{display:inline-flex;width:7mm;height:7mm;border-radius:50%;color:#fff;font-weight:800;align-items:center;justify-content:center;font-size:10pt}}
.safe{{margin-top:5mm;background:#fff;border-left:2mm solid {CORAL};padding:3.5mm 4.5mm;font-size:8.7pt;line-height:1.45;border-radius:2mm}}
/* cards */
.cards{{padding:16.5mm 10.5mm}}
.grid{{display:grid;grid-template-columns:repeat(3,63mm);grid-template-rows:repeat(3,88mm)}}
.cutnote{{position:absolute;bottom:7mm;left:0;right:0;text-align:center;font-size:7pt;color:#aaa}}
.card{{width:63mm;height:88mm;outline:.2mm dashed #c9c9c9;outline-offset:0;padding:3.4mm;background:linear-gradient(180deg,#fff 70%,color-mix(in srgb,var(--c) 7%,#fff));display:flex;flex-direction:column;background:#fff;position:relative}}
.card.leer{{background:#fff}}
.ch{{background:linear-gradient(135deg,var(--c),color-mix(in srgb,var(--c) 72%,#fff));color:#fff;border-radius:2.2mm;padding:2mm 2.6mm;display:flex;align-items:center;justify-content:space-between;font-weight:800;font-size:9.2pt;letter-spacing:.02em}}
.pips{{width:5.2mm;height:5.2mm}}
.sym{{font-size:11pt;font-weight:800}}
.typ{{font-size:6.8pt;text-transform:uppercase;letter-spacing:.16em;font-weight:700;color:var(--c);margin:2.4mm 0 1.4mm .6mm}}
.cb{{flex:1;padding:0 .6mm;display:flex;flex-direction:column;justify-content:flex-start;overflow:hidden}}
.cb p{{font-size:10pt;line-height:1.36;margin-bottom:1.6mm}}
.cb b{{color:var(--c)}}
.cb h3{{font-size:11.5pt;line-height:1.15;margin-bottom:1.8mm;color:{NAVY}}}
.cf{{display:flex;justify-content:space-between;align-items:flex-end;gap:2mm;font-size:6.2pt;color:#9aa0ad;margin-top:1mm}}
.brand{{white-space:nowrap;margin-left:auto}}.brand b{{color:{CORAL}}}
.skip{{font-style:italic}}
.card.t{{background:linear-gradient(#fff,#fff) padding-box}}
.card.t .ch{{background:{NAVY};box-shadow:inset 0 -1.2mm 0 var(--c)}}
.leit{{font-family:Fraunces;font-style:italic;font-weight:500;font-size:13.5pt!important;line-height:1.3!important;margin-top:6mm}}
.muster .cb p.m{{font-size:7.9pt;line-height:1.3;margin-bottom:1.3mm}}
.muster .cb i{{display:block;font-style:normal;font-weight:700;font-size:6.4pt;text-transform:uppercase;letter-spacing:.1em;color:{CORAL}}}
.zitat{{font-family:Fraunces;font-style:italic;font-weight:500;font-size:12pt!important;line-height:1.3!important;margin-top:2mm}}
.frage{{font-size:7.8pt!important;color:#5b6275;line-height:1.35!important;margin-top:auto}}
.szene .frage{{margin-top:1mm}}
.loes{{font-size:6.8pt;color:#6b7180;line-height:1.3;text-align:left}}
.kopfstand{{display:block;transform:rotate(180deg);border-top:.2mm solid #ddd;padding-top:1.2mm}}
.kk .cf,.ueb .cf,.szene .cf{{flex-direction:column;align-items:stretch}}
.kk .brand,.ueb .brand,.szene .brand{{display:none}}
.regel{{font-size:7.9pt!important;color:#5b6275;margin-top:auto}}
.werk .zitat{{font-size:11pt!important}}
.ref .cb p,.ref .cb li{{font-size:8.2pt;line-height:1.33}}
.ref .cb ol{{padding-left:4mm}}.ref .cb li{{margin-bottom:1.2mm}}
.ref .typ{{font-size:7.6pt;letter-spacing:.06em;text-transform:none;color:{NAVY};font-family:Fraunces;font-weight:600;font-size:11pt}}
.rahmen{{background:{CREAM};padding:2mm;border-radius:1.5mm;line-height:1.5!important}}
.rahmen span{{font-size:6.6pt;color:{CORAL};font-weight:700}}
.klein{{font-size:7.2pt!important;font-style:italic;color:#6b7180;margin-top:auto}}
b.g{{color:#3a9a55!important}}b.y{{color:#c99a1c!important}}b.r{{color:#c8463b!important}}b.u{{color:#7a7f8c!important}}
.lin{{border-bottom:.25mm solid #cfd3dc;height:7.5mm}}
/* board */
.board{{padding:14mm 14mm;background:{CREAM};text-align:center}}
.board h2{{font-size:26pt}}
.sub{{font-size:9pt;color:#5b6275;margin:2mm 0 4mm;line-height:1.4}}
.kompass{{width:168mm;height:168mm}}
.bt{{font-family:Jakarta;font-weight:800;font-size:5.2px;fill:#fff;letter-spacing:.2px}}
.bn{{font-family:Jakarta;font-weight:800;font-size:6px;fill:#fff}}
.leiste-t{{font-family:Fraunces;font-weight:600;font-size:14pt;margin-top:4mm;text-align:left}}
.leiste-t span{{font-family:Jakarta;font-size:8.5pt;color:#5b6275;margin-left:3mm}}
.leiste{{display:grid;grid-template-columns:repeat(9,1fr);gap:1.6mm;margin-top:2.5mm}}
.feld{{height:17mm;border-radius:3mm;background:#fff;border:.5mm solid {NAVY};display:flex;align-items:center;justify-content:center;font-weight:800;font-size:12pt}}
.feld.start{{font-size:9pt;background:#dfe7d8}}
.feld.end{{background:{NAVY};color:{CREAM};font-size:8.5pt}}
.legende{{display:grid;grid-template-columns:1fr 1fr;gap:5mm;margin-top:4mm;text-align:left;font-size:8.3pt;line-height:1.4}}
.legende b{{display:block;color:{CORAL};font-size:9pt}}
/* tokens */
.tokens{{padding:14mm 14mm}}
.tokens h2{{font-size:22pt}}.tokens h4{{font-size:11pt;margin:4mm 0 2mm;color:{CORAL}}}
.tokrow{{display:flex;flex-wrap:wrap;gap:0}}
.tok{{width:20mm;height:20mm;outline:.2mm dashed #bbb;display:flex;align-items:center;justify-content:center;flex-direction:column}}
.tok.herz svg{{width:13mm}}
.tok.marker{{width:30mm;background:{NAVY};color:{CREAM};font-weight:800;font-size:8pt;border-radius:0}}
.tok.marker span{{font-size:20pt;line-height:1}}
.tok.rede{{width:30mm;font-size:8pt;font-weight:800;color:{CORAL}}}.tok.rede svg{{width:11mm}}
.vote{{width:45mm;height:30mm;outline:.2mm dashed #bbb;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#fff;text-align:center;padding:2mm}}
.vote b{{font-family:Fraunces;font-size:17pt}}.vote span{{font-size:7.5pt;opacity:.9}}
.vote.k{{background:#3c8d7e}}.vote.d{{background:#c8553d}}
.pausek{{width:91mm;height:38mm;outline:.2mm dashed #bbb;padding:4mm;display:flex;flex-direction:column;gap:2.4mm;font-size:9pt;background:{CREAM}}}
.pausek b{{font-family:Fraunces;font-size:12pt}}
/* worksheets */
.ws{{padding:14mm 15mm}}
.wsh{{display:flex;gap:5mm;align-items:center;margin-bottom:5mm}}
.wsh img{{width:20mm;height:20mm;border-radius:50%}}
.wsh h2{{font-size:20pt}}.wsh p{{font-size:9pt;color:#5b6275;line-height:1.4;margin-top:1mm}}
table.schl,table.bil,table.plan,table.wochen{{width:100%;border-collapse:collapse}}
.schl th{{font-family:Fraunces;font-size:12pt;text-align:left;padding:2mm;border-bottom:.6mm solid {NAVY}}}
.schl td,.plan td{{vertical-align:top;padding:2mm;border-bottom:.25mm solid #ddd}}
.schl td:first-child,.plan td:first-child{{width:42mm;font-size:9.5pt}}
.schl td span,.plan td span{{display:block;font-size:7.6pt;color:#6b7180;line-height:1.3;margin-top:.8mm}}
.merk{{margin-top:6mm;font-size:10pt;font-weight:600}}
.bil th{{width:33.3%;background:var(--c);color:#fff;font-family:Fraunces;font-size:13pt;padding:3mm;text-align:left;vertical-align:top}}
.bil th span{{display:block;font-family:Jakarta;font-size:7.6pt;font-weight:400;margin-top:1mm}}
.bil td{{vertical-align:top;padding:0 2.5mm;border:.25mm solid #ddd}}
.ws h4{{font-size:13pt;margin:6mm 0 1mm;color:{CORAL}}}
.hint{{font-size:8.8pt;color:#5b6275;line-height:1.45;margin-bottom:2mm}}
.satz{{font-size:9.5pt;margin-top:2mm}}
.wochen th{{font-size:8pt;text-align:left;padding:1.8mm;background:{CREAM};border:.25mm solid #ddd}}
.wochen td{{height:13mm;border:.25mm solid #ddd;padding:1.5mm;font-weight:800}}
.bingo{{display:grid;grid-template-columns:repeat(4,1fr);gap:2mm;margin-top:3mm}}
.bingo div{{height:42mm;border:.4mm solid {NAVY};border-radius:3mm;display:flex;align-items:center;justify-content:center;text-align:center;padding:3mm;font-weight:700;font-size:10.5pt;line-height:1.3}}
table.saison{{width:100%;border-collapse:collapse}}.saison td{{vertical-align:top;padding:2.4mm 2mm;border-bottom:.3mm solid #ddd;font-size:8.8pt;line-height:1.4}}
.saison td:first-child{{width:34mm;font-family:Fraunces;font-size:11pt}}.saison td span{{display:block;font-family:Jakarta;font-size:7.4pt;color:#6b7180;margin-top:.8mm}}
.saison .sv{{color:{CORAL}!important;font-weight:700}}.saison .wd{{color:{NAVY}!important;margin-top:1.5mm}}.saison .lin{{height:5mm}}
.wochen th{{font-weight:600}}
.qrp{{padding:14mm 15mm}}.qrp h2{{font-size:22pt}}
.qrg{{display:grid;grid-template-columns:repeat(5,1fr);gap:3mm;margin-top:4mm}}
.qrc{{border:.25mm dashed #c9c9c9;border-radius:2mm;padding:2mm;text-align:center;font-size:7pt;line-height:1.25}}
.qrc svg{{width:100%;height:auto;display:block}}.qrc b{{display:block;margin-top:1mm;font-size:8pt}}.qrc span{{color:#6b7180}}
.qrc.main{{background:#fdeae6}}
.brief{{font-family:Fraunces;font-size:12pt;margin:5mm 0 2mm}}.brief.r{{text-align:right;margin-top:6mm}}
"""

pages = [cover, regel("Willkommen am Kompass", R1, "1"), regel("Gemeinsam gegen die Schleife", R2, "2"),
         regel("Muster erkennen, Nähe finden, reparieren", R3, "3"), regel("Schwierige Gespräche führen", R4, "4"),
         regel("Leicht, lustig, nah", R6, "5"), regel("Wenn es kracht", NOTFALL, "6"), regel("Bevor ihr loslegt", R5, "7"), board(), tokens()]
pages += sheets(cards + eigene)
pages += ws
pages.append(QRPAGE)
open(os.path.join(HERE, "spiel.html"),"w").write(f"<!doctype html><html lang='de'><head><meta charset='utf-8'><title>Liebst du mich noch? Das Spiel</title><style>{CSS}</style></head><body>{''.join(pages)}</body></html>")
print(len(cards)+9, "Karten,", len(pages), "Seiten")
