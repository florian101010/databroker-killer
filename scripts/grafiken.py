#!/usr/bin/env python3
"""Erzeugt die animierten Grafiken beider READMEs nach docs/assets/readme/ (Englisch unter en/). Nur Standardbibliothek.

Der Grundzustand jeder Grafik ist ihr bestes Standbild. Ohne Bewegung (Systemeinstellung oder `datei.svg#still`) werden
nur die Animationen abgeschaltet. Deshalb gehört nichts Wichtiges allein in eine Animation.
"""
import math
import random
from pathlib import Path

ZIEL = Path(__file__).resolve().parent.parent / "docs/assets/readme"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Inter,'Liberation Sans',Helvetica,Arial,sans-serif"
ROSA, AQUA, FLIEDER, GRUEN, GELB, ROT, HELL, MATT = (
    "#f5c2e7", "#8efff6", "#cba6f7", "#a6e3a1", "#f9e2af", "#f38ba8", "#f4f0ff", "#a9a6c9")

# Englische Fassung der Texte. Der Kopf enthält nur den Namen und gilt für beide Sprachen.
ENGLISCH = {
    "An": "To", "Adresshändler": "Data broker", "Betreff": "Subject", "Löschung nach DSGVO": "Erasure under GDPR",
    "Entwurf": "Draft", "Gesendet": "Sent", "Freigeben": "Approve",
    "Kein Versand ohne dein Ja": "Nothing is sent without your yes",
    "Claude schreibt den Löschantrag als Entwurf mit eigener Kennung. Erst nach dem Klick auf Freigeben wird er gesendet.":
        "Claude drafts the erasure request with its own reference. It is only sent after you click Approve.",
    "Kein Versand": "Nothing is sent", "ohne dein Ja.": "without your yes.",
    "Claude schreibt den Antrag.": "Claude drafts the request.", "Du liest ihn und gibst frei.": "You read and approve it.",
    "Wir prüfen Ihr Anliegen.": "We are looking into it.", "Senden Sie Ihren Ausweis.": "Please send your ID.",
    "Gelöscht und gesperrt.": "Erased and blocked.", "Frist und Erinnerung vorbei.": "Deadline and reminder over.",
    "Wartet": "Waiting", "Du bist dran": "Your turn", "Erledigt": "Done", "Beschwerde": "Complaint",
    "Jede Antwort wird sortiert": "Every reply gets sorted",
    "Vier Antworten im Postfach erhalten nacheinander die Label Wartet, Du bist dran, Erledigt und Beschwerde.":
        "One after another, four replies in the inbox get the labels Waiting, Your turn, Done and Complaint.",
    "Jede Antwort": "Every reply", "wird sortiert.": "gets sorted.",
    "„Wir prüfen“ ist noch": "“Looking into it”", "keine Löschung.": "is not an erasure.",
    "vollständig": "complete", "Grundstock": "basics", "geplant": "planned",
    "Ein Ablauf, drei Editionen": "One workflow, three editions",
    "Die Germany Edition ist vollständig, Europe ist ein Grundstock und US ist geplant.":
        "The Germany edition is complete, Europe covers the basics and US is planned.",
    "Ein Ablauf,": "One workflow,", "drei Editionen.": "three editions.",
    "Recht, Briefe und Firmen": "Law, letters and firms", "liegen je Land getrennt.": "are kept per country.",
}
englisch = False


def w(text: str) -> str:
    return ENGLISCH[text] if englisch else text


# Eigene Buchstaben: Umriss auf einem Raster von 10 x 14, zweiter Umriss ist die Innenfläche.
BUCHSTABEN = {
    "A": ("M2.4 0H7.6L10 2.4V14H7V9.6H3V14H0V2.4Z", "M3.4 3L3 3.4V6.7H7V3.4L6.6 3Z"),
    "B": ("M0 0H7.8L9.7 1.9V5.6L8.5 6.8L10 8.3V11.7L7.7 14H0Z", "M3 2.9V5.6H6.3L6.8 5.1V3.4L6.3 2.9ZM3 8.3V11.1H6.5L7 10.6V8.8L6.5 8.3Z"),
    "D": ("M0 0H7.4L10 2.6V11.4L7.4 14H0Z", "M3 3V11H6.2L7 10.2V3.8L6.2 3Z"),
    "E": ("M0 0H9.4L8.8 3H3V5.6H8L7.4 8.4H3V11H9.4L8.8 14H0Z", ""),
    "I": ("M0 0H3.2V14H0Z", ""),
    "K": ("M0 0H3V5.2L6.4 0H10L5.9 6.5L10 14H6.6L4 9L3 10.5V14H0Z", ""),
    "L": ("M0 0H3V11H9.2L8.6 14H0Z", ""),
    "O": ("M2.6 0H7.4L10 2.6V11.4L7.4 14H2.6L0 11.4V2.6Z", "M3.8 3L3 3.8V10.2L3.8 11H6.2L7 10.2V3.8L6.2 3Z"),
    "R": ("M0 0H7.6L10 2.4V6.6L8.2 8.4L10 14H6.9L5.3 9H3V14H0Z", "M3 2.9V6.2H6.4L7 5.6V3.5L6.4 2.9Z"),
    "T": ("M0 0H10L9.4 3H6.5V14H3.5V3H0Z", ""),
}


def wort(text: str, breite: float, hoehe: float, oben: float = 0) -> str:
    """Pfade eines Wortes in genau der gewünschten Breite. Ohne Gruppe, damit sie auch als Schnittmaske taugen."""
    luecke, teile, x = 1.5, [], 0.0
    for z in text:
        teile.append((x, "".join(BUCHSTABEN[z])))
        x += (3.2 if z == "I" else 10) + luecke
    sx, sy = breite / (x - luecke), hoehe / 14
    return "".join(f'<path transform="translate({a * sx:.2f} {oben}) scale({sx:.3f} {sy:.3f})" d="{d}"/>' for a, d in teile)


def skyline(rnd, x0, x1, boden, hmin, hmax, farbe, licht, anteil=0.25, stufe=(16, 34)):
    aus, x = [], x0
    while x < x1:
        b = min(rnd.randint(*stufe), x1 - x)
        h = rnd.randint(hmin, hmax)
        aus.append(f'<path fill="{farbe}" d="M{x} {boden}V{boden - h}H{x + b}V{boden}Z"/>')
        if rnd.random() < 0.3:
            aus.append(f'<path stroke="{farbe}" stroke-width="1.4" d="M{x + b // 2} {boden - h}v-{rnd.randint(6, 15)}"/>')
        for fy in range(boden - h + 5, boden - 5, 7):
            for fx in range(x + 4, x + b - 4, 6):
                if rnd.random() < anteil:
                    aus.append(f'<path fill="{rnd.choice(licht)}" opacity=".75" d="M{fx} {fy}h2.6v3h-2.6z"/>')
        x += b
    return "".join(aus)


def sterne(rnd, n, b, h, meiden=lambda x, y: False):
    aus = []
    while len(aus) < n:
        x, y, r = rnd.uniform(8, b - 8), rnd.uniform(6, h), rnd.choice((0.5, 0.6, 0.9))
        if not meiden(x, y):
            aus.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#dcd0ff" opacity="{rnd.choice((.35, .55, .8))}"/>')
    return "".join(aus)


def funkeln(x, y, r, farbe, klasse=""):
    k = r * 0.16
    return (f'<path class="{klasse}" fill="{farbe}" d="M{x} {y - r}L{x + k} {y - k}L{x + r} {y}L{x + k} {y + k}'
            f'L{x} {y + r}L{x - k} {y + k}L{x - r} {y}L{x - k} {y - k}Z"/>')


def briefkasten(x, y, s=1.0):
    return f'''<g transform="translate({x} {y}) scale({s})"><path fill="#15122b" d="M9 26h6v24H9z"/><path fill="#0b0a18" d="M3 49h18v3H3z"/>
<path fill="#ffcf6b" d="M0 5L4 0H22L26 5V27H0Z"/><path fill="#ffe9a8" d="M4 0H22L26 5H0Z"/><path fill="#e08f4f" d="M20 5h6v22h-6z"/>
<path fill="#241d43" d="M4 10h13v3H4z"/><path fill="none" stroke="#7a4a3d" stroke-width="1.3" d="M6 18h9M6 21.5h6"/></g>'''


FLIEGER = ('<path fill="#fff" d="M0 0L-25 -9L-18 0Z"/><path fill="#b9b2ff" d="M0 0L-18 0L-21 9Z"/>'
           '<path fill="#7f74d6" d="M-18 0L-21 9L-13.500 2.600Z"/>')


def datei(name, b, h, breite, titel, beschreibung, stil, defs, inhalt):
    text = f'''<svg id="still" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {b} {h}" width="{breite}" height="{breite * h // b}" role="img" aria-labelledby="title description">
<title id="title">{titel}</title><desc id="description">{beschreibung}</desc>
<style>{stil}
#still:target *{{animation:none!important}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}</style>
<defs>{defs}</defs>
{inhalt}
</svg>
'''
    ziel = ZIEL / "en" if englisch else ZIEL
    ziel.mkdir(parents=True, exist_ok=True)
    (ziel / name).write_text(text, encoding="utf-8")
    print(f"{ziel.name}/{name}: {len(text) // 1024} KB")


def verlauf(id_, farben, richtung='x1="0" y1="0" x2="0" y2="1"'):
    return f'<linearGradient id="{id_}" {richtung}>' + "".join(
        f'<stop offset="{o}" stop-color="{f}"/>' for o, f in farben) + "</linearGradient>"


HIMMEL = verlauf("himmel", [(0, "#0f0f26"), (.35, "#211d4b"), (.62, "#584089"), (.8, "#b36ebb"), (.92, "#ec8eab")])


def kopf():
    rnd = random.Random(17)
    takt = "13s"
    # Turm des Datenhändlers. Jedes Fenster ist ein Datensatz.
    tx, ty, tb = 520, 34, 118
    treffer = (tx, 150)
    fenster, stil = [], []
    felder = [(tx + 11 + s * 14, ty + 76 + z * 13) for z in range(8) for s in range(7)]
    for i, (fx, fy) in enumerate(felder):
        weg = math.dist((fx, fy), treffer)
        an = 40 + weg / 150 * 20
        rest = i in (6, 13, 34, 48)
        kopfform = f'<path d="M{fx + 3} {fy}h4v4h-4zM{fx} {fy + 9}v-2.500l2-1.500h6l2 1.500v2.500z"/>'
        fenster.append(f'<g fill="#3a2f63">{kopfform}</g>')
        if not rest:
            fenster.append(f'<g class="f{int(an)}" fill="{rnd.choice(("#ff8fd0", "#ffb3a0", "#ffd9a0", "#ff8fd0"))}" opacity="0">{kopfform}</g>')
        else:
            fenster.append(f'<g fill="#ff8fd0" opacity=".85">{kopfform}</g>')
    for p in sorted({int(40 + math.dist(f, treffer) / 150 * 20) for f in felder}):
        stil.append(f"@keyframes a{p}{{0%,{p}%{{opacity:.95}}{p + .6:.1f}%{{opacity:0}}{p + 1.4:.1f}%{{opacity:.6}}{p + 2}%,96%{{opacity:0}}100%{{opacity:.95}}}}"
                    f".f{p}{{animation:a{p} {takt} linear infinite}}")
    # Die Karte auf der Anzeigetafel zerfällt in Quadrate.
    pixel = []
    for z in range(7):
        for s in range(9):
            if rnd.random() < .62:
                dx, dy, v = rnd.randint(6, 34), -rnd.randint(4, 26), rnd.randint(0, 3)
                pixel.append(f'<path class="p p{v}" style="--x:{dx}px;--y:{dy}px" opacity="0" fill="{rnd.choice((ROSA, "#ff8fd0", AQUA, FLIEDER))}" d="M{tx + 22 + s * 8} {ty + 14 + z * 7}h5v5h-5z"/>')
    stil.append(f'''
.karte{{animation:karte {takt} linear infinite}}@keyframes karte{{0%,46%{{opacity:1}}50%,96%{{opacity:0}}100%{{opacity:1}}}}
.haken{{animation:haken {takt} linear infinite}}@keyframes haken{{0%,54%{{opacity:0}}57%,95%{{opacity:1}}98%,100%{{opacity:0}}}}
.p{{animation:p {takt} cubic-bezier(.2,.7,.4,1) infinite}}.p1{{animation-name:p1}}.p2{{animation-name:p2}}
@keyframes p{{0%,45%{{opacity:0;transform:none}}47%{{opacity:1;transform:none}}62%,100%{{opacity:0;transform:translate(var(--x),var(--y))}}}}
@keyframes p1{{0%,46%{{opacity:0;transform:none}}49%{{opacity:1;transform:none}}66%,100%{{opacity:0;transform:translate(var(--x),var(--y))}}}}
@keyframes p2{{0%,47%{{opacity:0;transform:none}}51%{{opacity:1;transform:none}}70%,100%{{opacity:0;transform:translate(var(--x),var(--y))}}}}
.flug{{animation:flug {takt} infinite}}
@keyframes flug{{0%,8%{{opacity:0;transform:translate(446px,190px) rotate(-50deg) scale(.4);animation-timing-function:ease-out}}11%{{opacity:1;transform:translate(438px,168px) rotate(-70deg) scale(.8)}}
17%{{transform:translate(414px,150px) rotate(-170deg) scale(1)}}22%{{transform:translate(396px,166px) rotate(-262deg)}}27%{{transform:translate(414px,184px) rotate(-352deg)}}
33%{{opacity:1;transform:translate(462px,176px) rotate(-376deg)}}39.500%{{opacity:1;transform:translate({tx}px,150px) rotate(-386deg)}}40%,100%{{opacity:0;transform:translate({tx}px,150px) rotate(-386deg)}}}}
.spur{{stroke-dasharray:190 400;animation:spur {takt} linear infinite}}@keyframes spur{{0%,10%{{stroke-dashoffset:190;opacity:0}}11%{{opacity:.8}}39%{{stroke-dashoffset:0;opacity:.8}}50%,100%{{stroke-dashoffset:0;opacity:0}}}}
.puls{{transform-box:fill-box;transform-origin:center;animation:puls {takt} ease-out infinite}}@keyframes puls{{0%,39.500%{{opacity:0;transform:scale(.1)}}40%{{opacity:1;transform:scale(.2)}}52%,100%{{opacity:0;transform:scale(3)}}}}
.glanz{{animation:glanz {takt} ease-in-out infinite}}@keyframes glanz{{0%,58%{{transform:translateX(-120px)}}72%,100%{{transform:translateX(560px)}}}}
.st{{animation:st 5s ease-in-out infinite}}.st2{{animation-delay:-2.500s}}@keyframes st{{50%{{opacity:.25}}}}
.w{{animation:w 6s ease-in-out infinite}}.w2{{animation-delay:-3s}}@keyframes w{{50%{{transform:translateX(9px)}}}}''')
    schrift = wort("DATABROKER", 372, 45) + wort("KILLER", 372, 72, 54)
    wasser = "".join(f'<path class="w {"w2" if i % 2 else ""}" stroke="{rnd.choice(("#ff8fd0", "#ffb3a0", "#8a6fd0", AQUA))}" stroke-width="1.2" opacity="{rnd.choice((.3, .5, .7))}" d="M{rnd.randint(10, 700)} {rnd.randint(216, 240)}h{rnd.randint(8, 34)}"/>' for i in range(46))
    defs = (HIMMEL + verlauf("mond", [(0, "#fff0c2"), (.5, "#ffad94"), (1, "#ff5fb4")])
            + verlauf("chrom", [(0, "#fff6ff"), (.36, "#e4d6ff"), (.5, "#a99bff"), (.52, "#fbe9ff"), (.8, "#c0d2ff"), (1, "#7df3ea")], 'gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="0" y2="126"')
            + verlauf("turm", [(0, "#2a2350"), (1, "#120f26")], 'x1="0" y1="0" x2="1" y2="0"')
            + verlauf("blitz", [(0, "#fff"), (1, "#fff")]).replace('stop-color="#fff"/>', 'stop-color="#fff" stop-opacity="0"/>', 1)
            + verlauf("see", [(0, "#614d9b"), (.5, "#302d63"), (1, "#111329")])
            + '<radialGradient id="schein"><stop offset="0" stop-color="#fc7ed6" stop-opacity=".75"/><stop offset="1" stop-color="#fc7ed6" stop-opacity="0"/></radialGradient>'
            + '<filter id="neon" x="-20%" y="-40%" width="140%" height="180%"><feGaussianBlur stdDeviation="7"/></filter>'
            + f'<clipPath id="rand"><rect width="720" height="252" rx="14"/></clipPath><clipPath id="wortform">{schrift}</clipPath>'
            + '<clipPath id="streifen"><path d="M440 0H720V112H440ZM440 115H720V126H440ZM440 130H720V139H440ZM440 144H720V151H440ZM440 157H720V163H440ZM440 170H720V174H440Z"/></clipPath>')
    m = tx + tb / 2
    inhalt = f'''<g clip-path="url(#rand)"><path fill="url(#himmel)" d="M0 0H720V252H0Z"/>
{sterne(rnd, 85, 720, 110, lambda x, y: 440 < x < 710 and y > 20)}
{funkeln(66, 30, 6, AQUA, "st")}{funkeln(424, 24, 7, "#ffd9a0", "st st2")}{funkeln(690, 40, 5, ROSA, "st")}
<circle cx="{m}" cy="112" r="150" fill="url(#schein)"/><g clip-path="url(#streifen)"><circle cx="{m}" cy="106" r="88" fill="url(#mond)"/></g>
<g opacity=".55">{skyline(rnd, 0, 720, 212, 24, 62, "#8a55a8", ("#ffc0b0", "#ffd9e8"), .12)}</g>
{skyline(rnd, 0, 500, 214, 12, 40, "#2b2456", ("#ff8fd0", "#8efff6", "#ffd9a0"), .22)}{skyline(rnd, 656, 720, 214, 40, 96, "#2b2456", ("#ff8fd0", "#8efff6", "#ffd9a0"), .22)}
<path fill="url(#see)" d="M0 212H720V252H0Z"/><path stroke="#ff9bd3" stroke-width="1" opacity=".7" d="M0 212.500H720"/>{wasser}
<path fill="#0c0a1c" d="M{tx - 10} 218V206h{tb + 20}v12Z"/>
<path fill="url(#turm)" d="M{tx} 212V{ty + 8}l8-8h{tb - 16}l8 8V212Z"/><path fill="none" stroke="#ff8fd0" stroke-width="1.4" opacity=".9" d="M{tx} 206V{ty + 8}l8-8h{tb - 16}l8 8V206"/>
<path stroke="#2a2350" stroke-width="2.500" d="M{tx + 24} {ty}v-22M{tx + tb - 24} {ty}v-14"/><circle class="st" cx="{tx + 24}" cy="{ty - 23}" r="2.200" fill="#ff5f9e"/><circle class="st st2" cx="{tx + tb - 24}" cy="{ty - 15}" r="2" fill="#ff5f9e"/>
<path fill="#0d0b1e" stroke="{AQUA}" stroke-width="1.300" d="M{tx + 13} {ty + 9}h{tb - 26}v56h-{tb - 26}z"/>
<g class="karte" opacity="0"><path fill="#ff8fd0" d="M{tx + 24} {ty + 20}h20v20h-20z" opacity=".25"/><circle cx="{tx + 34}" cy="{ty + 27}" r="4.500" fill="#ffd9e8"/><path fill="#ffd9e8" d="M{tx + 26} {ty + 40}c0-10 16-10 16 0z"/>
<path stroke="{ROSA}" stroke-width="3" d="M{tx + 51} {ty + 22}h40M{tx + 51} {ty + 30}h30M{tx + 51} {ty + 38}h36"/><path stroke="{FLIEDER}" stroke-width="3" opacity=".7" d="M{tx + 24} {ty + 49}h67M{tx + 24} {ty + 57}h46"/></g>
{"".join(pixel)}
<g class="haken"><path fill="none" stroke="{AQUA}" stroke-width="6" stroke-linejoin="bevel" d="M{m - 16} {ty + 36}l11 12l22-24"/></g>
{"".join(fenster)}
<circle class="puls" cx="{treffer[0]}" cy="{treffer[1]}" r="20" fill="none" stroke="#fff" stroke-width="2.500" opacity="0"/>
<path fill="#0a0918" d="M0 252V240H372V232H498V252Z"/><path fill="none" stroke="{AQUA}" stroke-width="1.200" opacity=".8" d="M0 240H372V232H498V252"/>{briefkasten(434, 191, .8)}
<path class="spur" fill="none" stroke="#fff" stroke-width="1.300" opacity=".55" d="M446 190C440 150 404 140 397 162C392 184 424 190 462 176C484 168 502 158 {tx - 26} 160"/>
<g class="flug" style="transform:translate({tx - 14}px,150px) rotate(-26deg)">{FLIEGER}</g>
<g transform="translate(58 50) skewX(-12)"><g fill="#e34fc8" filter="url(#neon)" opacity=".55">{schrift}</g><g fill="#14102b" transform="translate(5 6)">{schrift}</g><g fill="#8a55d8" transform="translate(2.500 3)">{schrift}</g>
<g clip-path="url(#wortform)"><path fill="url(#chrom)" d="M-5 -5H400V135H-5Z"/><path class="glanz" transform="translate(-120 0)" fill="#fff" opacity=".75" d="M0 -5h26l-20 140h-26z"/></g></g></g>'''
    datei("kopf.svg", 720, 252, 1440, "Databroker-Killer",
          "Ein Papierflieger startet an einem gelben Briefkasten und trifft den Turm eines Datenhändlers. Fenster für Fenster gehen die gespeicherten Personen aus.",
          "".join(stil), defs, inhalt)


def farbzeile(text, farben):
    """Farbverlauf als eine feste Farbe je Buchstabe. Text mit `fill="url(#…)"` zeichnet Safari auf dem iPhone unscharf."""
    def ton(p):
        for (a, fa), (b, fb) in zip(farben, farben[1:]):
            if p <= b:
                q = (p - a) / (b - a)
                return "#" + "".join(f"{round(int(fa[i:i + 2], 16) * (1 - q) + int(fb[i:i + 2], 16) * q):02x}" for i in (1, 3, 5))
        return farben[-1][1]
    return "".join(z if z == " " else f'<tspan fill="{ton((i + .5) / len(text))}">{z}</tspan>' for i, z in enumerate(text))


def feld(name, titel, beschreibung, zeilen, text, fenster, stil, samen):
    """Zwischengrafik: links Aussage über der Stadt, rechts ein Fenster."""
    rnd = random.Random(samen)
    titel, beschreibung, zeilen, text = w(titel), w(beschreibung), [w(z) for z in zeilen], [w(z) for z in text]
    bunt = farbzeile(zeilen[1], [(0, "#ffd9a0"), (.55, ROSA), (1, "#b4befe")])
    defs = (HIMMEL
            + '<clipPath id="rand"><rect x="1" y="1" width="798" height="258" rx="18"/></clipPath>')
    inhalt = f'''<g clip-path="url(#rand)"><path fill="url(#himmel)" d="M0 0H800V260H0Z"/>{sterne(rnd, 45, 800, 130)}{funkeln(286, 38, 7, AQUA, "st")}
<g opacity=".5">{skyline(rnd, 0, 800, 262, 26, 58, "#8a55a8", ("#ffc0b0",), .1)}</g>{skyline(rnd, 0, 800, 262, 10, 34, "#231d49", ("#ff8fd0", "#8efff6", "#ffd9a0"), .25)}
<g font-family="{SANS}" font-weight="700" font-size="32" letter-spacing="-.6"><text x="30" y="66" fill="{HELL}">{zeilen[0]}</text><text x="30" y="104">{bunt}</text></g>
<g font-family="{SANS}" font-size="17" fill="#d9d3f5">{"".join(f'<text x="30" y="{140 + i * 24}">{t}</text>' for i, t in enumerate(text))}</g>
<rect x="318" y="20" width="460" height="220" rx="14" fill="#141226" stroke="#6b5ca8" stroke-width="1.500"/>{fenster}</g>
<rect x="1" y="1" width="798" height="258" rx="18" fill="none" stroke="#4a4180" stroke-width="1.500"/>'''
    datei(name, 800, 260, 1600, titel, beschreibung,
          ".st{animation:st 5s ease-in-out infinite}@keyframes st{50%{opacity:.25}}" + stil, defs, inhalt)


def freigabe():
    fenster = f'''<g font-family="{SANS}" font-size="18"><text x="342" y="54" fill="{MATT}">{w("An")}</text><text x="420" y="54" fill="{HELL}">{w("Adresshändler")}</text>
<text x="342" y="84" fill="{MATT}">{w("Betreff")}</text><text x="420" y="84" fill="{HELL}">{w("Löschung nach DSGVO")}</text></g><text x="420" y="110" font-family="{MONO}" font-size="17" fill="{AQUA}">DABRO-DE-7K2MPA</text>
<path stroke="#38315f" d="M319 126H777"/><g stroke="#5a5190" stroke-width="7" stroke-linecap="round"><path class="l l1" pathLength="100" d="M346 146H740"/><path class="l l2" pathLength="100" d="M346 163H700"/><path class="l l3" pathLength="100" d="M346 180H560"/></g>
<g font-family="{SANS}" font-weight="600" font-size="17"><g><path fill="{GELB}" d="M342 212l6-7 6 7-6 7z"/><text x="364" y="218" fill="{GELB}">{w("Entwurf")}</text></g>
<g class="gesendet" opacity="0"><rect x="338" y="198" width="180" height="30" fill="#141226"/><path fill="none" stroke="{GRUEN}" stroke-width="3" d="M341 212l6 6 11-12"/><text x="366" y="218" fill="{GRUEN}">{w("Gesendet")}</text></g>
<g class="taste"><rect x="620" y="194" width="138" height="34" rx="9" fill="{FLIEDER}"/><text x="689" y="217" text-anchor="middle" fill="#1b1430">{w("Freigeben")}</text></g></g>
<path class="zeiger" transform="translate(728 212)" fill="#fff" stroke="#141226" stroke-width="1.500" d="M0 0V21L5.500 16L9.500 24.500L13 23L9 14.500H16Z"/>'''
    stil = '''.l{stroke-dasharray:100;animation:l1 9s ease-out infinite}.l2{animation-name:l2}.l3{animation-name:l3}
@keyframes l1{0%,3%{stroke-dashoffset:101}13%,100%{stroke-dashoffset:0}}@keyframes l2{0%,13%{stroke-dashoffset:101}22%,100%{stroke-dashoffset:0}}@keyframes l3{0%,22%{stroke-dashoffset:101}29%,100%{stroke-dashoffset:0}}
.zeiger{animation:z 9s ease-in-out infinite}@keyframes z{0%,36%{transform:translate(560px,150px)}52%,100%{transform:translate(728px,212px)}}
.taste{transform-box:fill-box;transform-origin:center;animation:t 9s infinite}@keyframes t{0%,55%{transform:none;opacity:1}57%{transform:scale(.93)}60%{transform:none;opacity:1}64%,96%{opacity:.35}100%{opacity:1}}
.gesendet{animation:g 9s infinite}@keyframes g{0%,60%{opacity:0}64%,96%{opacity:1}100%{opacity:0}}'''
    feld("freigabe.svg", "Kein Versand ohne dein Ja", "Claude schreibt den Löschantrag als Entwurf mit eigener Kennung. Erst nach dem Klick auf Freigeben wird er gesendet.",
         ("Kein Versand", "ohne dein Ja."), ("Claude schreibt den Antrag.", "Du liest ihn und gibst frei."), fenster, stil, 5)


def postfach():
    zeilen = [("Wir prüfen Ihr Anliegen.", "Wartet", GELB), ("Senden Sie Ihren Ausweis.", "Du bist dran", ROT),
              ("Gelöscht und gesperrt.", "Erledigt", GRUEN), ("Frist und Erinnerung vorbei.", "Beschwerde", FLIEDER)]
    fenster, stil = "", ""
    for i, (betreff, label, farbe) in enumerate(zeilen):
        betreff, label = w(betreff), w(label)
        y, b, p = 24 + i * 53, 24 + len(label) * 9.3, 8 + i * 13
        fenster += (f'<g><path fill="none" stroke="{farbe}" stroke-width="1.800" d="M340 {y + 18}h22v16h-22zl11 9l11-9"/><text x="378" y="{y + 32}" font-family="{SANS}" font-size="18" fill="{HELL}">{betreff}</text>'
                    f'<g class="e{i}"><rect x="{762 - b:.0f}" y="{y + 11}" width="{b:.0f}" height="30" rx="15" fill="{farbe}" opacity=".18"/><text x="{762 - b / 2:.0f}" y="{y + 32}" text-anchor="middle" font-family="{SANS}" font-weight="600" font-size="16" fill="{farbe}">{label}</text></g></g>')
        if i:
            fenster += f'<path stroke="#38315f" d="M319 {y}H777"/>'
        stil += (f".e{i}{{transform-box:fill-box;transform-origin:right center;animation:e{i} 11s cubic-bezier(.2,1.300,.4,1) infinite}}"
                 f"@keyframes e{i}{{0%,{p}%{{opacity:0;transform:scale(.6)}}{p + 5}%,96%{{opacity:1;transform:none}}100%{{opacity:0;transform:none}}}}")
    feld("postfach.svg", "Jede Antwort wird sortiert", "Vier Antworten im Postfach erhalten nacheinander die Label Wartet, Du bist dran, Erledigt und Beschwerde.",
         ("Jede Antwort", "wird sortiert."), ("„Wir prüfen“ ist noch", "keine Löschung."), fenster, stil, 9)


def editionen():
    rnd = random.Random(4)
    fenster, stil = "", ""
    for i, (name, stand, farbe, x, anteil) in enumerate((("Germany", "vollständig", AQUA, 344, 1), ("Europe", "Grundstock", ROSA, 494, .3), ("US", "geplant", MATT, 644, 0))):
        umriss = f"M{x} 172V96h26V58h34v24h22v-14h26V172Z"
        strich = 'stroke-dasharray="5 5"' if not anteil else ""
        fenster += f'<path fill="{"#231d49" if anteil else "none"}" stroke="{farbe}" stroke-width="1.800" {strich} d="{umriss}"/>'
        for fx in range(x + 7, x + 96, 12):
            for fy in range(66, 164, 13):
                s = fx - x
                oben = 104 if s < 26 else 66 if s < 58 else 90 if s < 80 else 76
                if fy >= oben and s not in (21 + 2, 55) and anteil:
                    if rnd.random() < anteil:
                        k = (164 - fy) // 13
                        fenster += f'<path class="h h{k}" fill="{rnd.choice((farbe, "#ffd9a0", farbe))}" d="M{fx} {fy}h6v7h-6z"/>'
                    else:
                        fenster += f'<path fill="#3a2f63" d="M{fx} {fy}h6v7h-6z"/>'
        fenster += f'<text x="{x + 54}" y="200" text-anchor="middle" font-family="{SANS}" font-weight="700" font-size="20" fill="{HELL}">{name}</text><text x="{x + 54}" y="223" text-anchor="middle" font-family="{SANS}" font-size="16" fill="{farbe}">{w(stand)}</text>'
    fenster += '<path stroke="#6b5ca8" stroke-width="1.500" d="M334 172.500H764"/>'
    for k in range(9):
        stil += f".h{k}{{animation:h{k} 10s infinite}}@keyframes h{k}{{0%,{4 + k * 4}%{{opacity:.08}}{7 + k * 4}%,95%{{opacity:1}}100%{{opacity:.08}}}}"
    feld("editionen.svg", "Ein Ablauf, drei Editionen", "Die Germany Edition ist vollständig, Europe ist ein Grundstock und US ist geplant.",
         ("Ein Ablauf,", "drei Editionen."), ("Recht, Briefe und Firmen", "liegen je Land getrennt."), fenster, stil, 12)


def sprachknopf(kuerzel, name, aktiv):
    """Knopf mit Flagge für den Wechsel zwischen den READMEs."""
    if kuerzel == "de":
        flagge = '<path fill="#1a1a1a" d="M14 11h33v8H14z"/><path fill="#dd2c2c" d="M14 18.300h33v8H14z"/><path fill="#ffce3a" d="M14 25.600h33v7.400H14z"/>'
    else:
        flagge = ('<path fill="#24408e" d="M14 11h33v22H14z"/><path stroke="#fff" stroke-width="4.600" d="M14 11l33 22M47 11L14 33"/>'
                  '<path stroke="#d5203a" stroke-width="1.800" d="M14 11l33 22M47 11L14 33"/><path stroke="#fff" stroke-width="7.400" d="M30.500 11v22M14 22h33"/>'
                  '<path stroke="#d5203a" stroke-width="4.200" d="M30.500 11v22M14 22h33"/>')
    rand, fuellung, schrift = (AQUA, "#2b2456", HELL) if aktiv else ("#6b5ca8", "#141226", MATT)
    text = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 148 44" width="148" height="44" role="img" aria-label="{name}">
<defs><clipPath id="f"><rect x="14" y="11" width="33" height="22" rx="4"/></clipPath></defs>
<rect x="1" y="1" width="146" height="42" rx="12" fill="{fuellung}" stroke="{rand}" stroke-width="{2 if aktiv else 1.5}"/><g clip-path="url(#f)">{flagge}</g>
<text x="60" y="28" font-family="{SANS}" font-weight="600" font-size="17" fill="{schrift}">{name}</text></svg>
'''
    (ZIEL / f"sprache-{kuerzel}{'-aktiv' if aktiv else ''}.svg").write_text(text, encoding="utf-8")


def vorschau():
    """Vorschaubild für geteilte Links, 1280 x 640. Das PNG entsteht daraus im Browser, siehe AGENTS.md."""
    kopfbild = (ZIEL / "kopf.svg").read_text(encoding="utf-8")
    innen = kopfbild[kopfbild.index("<style>"):kopfbild.rindex("</svg>")]
    text = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640" role="img" aria-label="Databroker-Killer. Hol deine Daten bei Datenhändlern heraus.">
<path fill="#0a0918" d="M0 0H1280V640H0Z"/><svg width="1280" height="448" viewBox="0 0 720 252">{innen}</svg>
<g font-family="{SANS}"><text x="66" y="528" font-weight="700" font-size="46" letter-spacing="-.8" fill="{HELL}">Hol deine Daten bei Datenhändlern heraus.</text>
<text x="66" y="582" font-size="29" fill="{MATT}">Ein Skill für Claude. Kein Versand ohne dein Ja.</text></g>
</svg>
'''
    (ZIEL.parent / "social-preview.svg").write_text(text, encoding="utf-8")
    print(f"social-preview.svg: {len(text) // 1024} KB")


if __name__ == "__main__":
    kopf()
    for englisch in (False, True):
        freigabe()
        postfach()
        editionen()
    for kuerzel, name in (("de", "Deutsch"), ("en", "English")):
        sprachknopf(kuerzel, name, True)
        sprachknopf(kuerzel, name, False)
    vorschau()
