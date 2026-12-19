---
name: freemapper.de
description: Die Website der freemapper-Suite: ruhig, flach, mit der Karte als Bild im Mittelpunkt.
colors:
  paper: "#fafafa"
  ink: "#1d1d1f"
  band: "#ececef"
  hairline: "#c8c8cc"
  muted-ink: "#55555b"
  card: "#ffffff"
  map-blue: "#0b6bcb"
  on-map-blue: "#ffffff"
  control-orange: "#f07800"
  outage-amber: "#b26a00"
typography:
  display:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "3.25rem"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "2rem"
    fontWeight: 700
    lineHeight: 1.15
    letterSpacing: "-0.02em"
  title:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "1.2rem"
    fontWeight: 700
    lineHeight: 1.15
  body:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Inter, system-ui, sans-serif"
    fontSize: "0.875rem"
    fontWeight: 600
rounded:
  sm: "6px"
  md: "8px"
  lg: "10px"
  pill: "999px"
spacing:
  sm: "0.75rem"
  md: "1.25rem"
  lg: "3rem"
components:
  button-primary:
    backgroundColor: "{colors.map-blue}"
    textColor: "{colors.on-map-blue}"
    rounded: "{rounded.md}"
    padding: "0.6rem 1.15rem"
  button-secondary:
    backgroundColor: "transparent"
    textColor: "{colors.map-blue}"
    rounded: "{rounded.md}"
    padding: "0.6rem 1.15rem"
  card:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.lg}"
    padding: "1.4rem 1.5rem"
  state-chip:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.pill}"
    padding: "0.2rem 0.8rem"
---

# Design System: freemapper.de

Die Tokens stammen aus `static/css/site.css`; die Farbwerte sind die der Suite (freemapper-core, `suite.css`, core ADR 0030). Die Seite folgt `prefers-color-scheme`: Die Frontmatter-Werte gelten hell, der Abschnitt Colors nennt die dunklen.

## Overview

**Creative North Star: "Das Kartenblatt"**

Die Seite ist ein ruhiges Blatt, auf dem die Karte den Vorrang hat. Flächen sind flach und einfarbig, Trennung kommt von Haarlinien und einem leicht abgesetzten Band, nicht von Schatten. Alles, was nach Werbung aussieht, fehlt. Die Seite erklärt, was die Programme tun, und zeigt es an echten Karten.

**Key Characteristics:**
- Flache Flächen, Haarlinien, Schatten nur für das Hero-Kartenbild und Karten unter dem Zeiger.
- Ein Akzent (Blau) für Handlung, Orange nur als Wegmarke.
- Inter als einzige Schrift, selbst gehostet, eng gesetzt in Überschriften.
- Echte Kartenbilder statt Illustrationen.
- Hell und dunkel gleichberechtigt.

## Colors

Neutrale Grautöne tragen die Seite, ein einzelnes Blau führt zur Handlung.

### Primary
- **Map Blue** (#0b6bcb hell, #6cb0ff dunkel): Knöpfe, Links, aktives Handbuchkapitel, Fokusring.

### Secondary
- **Control Orange** (#f07800): nur die Ziffern der Schrittfolge, wie der Postenschirm.

### Neutral
- **Paper** (#fafafa hell, #1c1c1e dunkel): Seitenhintergrund.
- **Ink** (#1d1d1f hell, #f2f2f7 dunkel): Text.
- **Band** (#ececef hell, #2c2c2e dunkel): Hero, Fuß, Codeblöcke.
- **Hairline** (#c8c8cc hell, #48484a dunkel): alle Trennlinien und Rahmen.
- **Muted Ink** (#55555b hell, #b0b0b7 dunkel): Einleitung, Fußnoten, Nebentext.
- **Card** (#ffffff hell, #232326 dunkel): Karten, Chips, Beispielkacheln.
- **Outage Amber** (#b26a00): Rahmen und Tönung des Hinweises „Bekannte Störung“.

### Named Rules
**The One Blue Rule.** Blau steht nur für etwas, das man anklicken oder das gerade aktiv ist. Orange erscheint nie auf Flächen, die man bedient.

## Typography

**Font:** Inter (variabel, selbst gehostet, Fallback system-ui). Die Schrift ist Teil des Suite-Looks und bleibt.

### Hierarchy
- **Display** (700, `clamp(2.1rem, 4.5vw, 3.25rem)`, 1.15, -0.02em): Seitentitel.
- **Headline** (700, `clamp(1.5rem, 2.6vw, 2rem)`): Abschnittsüberschriften.
- **Title** (700, 1.2rem): Kartentitel, Unterabschnitte.
- **Body** (400, 1.0625rem, 1.6): Fließtext, Zeilenlänge höchstens 46 rem.
- **Label** (600, 0.85 bis 0.95rem): Rolle, Bundesland, Zähler.

Code und Prüfsummen stehen in der System-Monospace, nur dort.

## Layout

Ein Container von 72 rem mit 1,25 rem Rand. Der Hero ist ein Zweispalter (Text, Karte), das Handbuch ein Raster aus 16 rem Kapitelliste und Text. Abschnitte trennen 3,5 bis 4 rem; Gruppen innerhalb eines Abschnitts sitzen enger. Unter 52 rem (Handbuch 60 rem) wird alles einspaltig. Der Download-Block wird dort zu gestapelten Blöcken je System.

## Elevation & Depth

Flach. Zwei Ausnahmen: das Hero-Kartenbild (`0 12px 32px rgb(0 0 0 / 0.14)`) und verlinkte Karten unter Zeiger oder Fokus (`0 6px 20px rgb(0 0 0 / 0.12)` mit Akzentrahmen).

## Shapes

Radien 6 bis 10 px für Bilder, Karten und Knöpfe, volle Rundung nur für Chips und Schrittziffern. Ein Rahmen ist immer rundum, nie nur an einer Kante.

## Components

### Buttons
Primär: Blau gefüllt, weiße (dunkel: schwarze) Schrift, 8 px Radius, beim Zeiger leicht heller. Sekundär: durchsichtig mit blauem Rahmen. Im Kopf der Seite kleiner; auf dem Handy dort ausgeblendet, weil der Hero denselben Knopf hat.

### Cards
Weiße Fläche, Haarlinie, 10 px Radius. Verlinkte Karten sind ganz klickbar über den Link „Mehr zu …“.

### Chips
Länder als Kapseln mit Haarlinie. Ein Stern verweist auf die Fußnote mit den Einschränkungen.

### Navigation
Eine Zeile Textlinks, ein Knopf, Sprachlink, GitHub-Symbol. Im Handbuch eine einklappbare Kapitelliste, auf dem Handy eingeklappt.

### Downloads
Tabelle mit System, Datei, Größe und Prüfsumme; unter 52 rem ein Block je System ohne Prüfsumme.

### Layer-Raster
Quadratische Vorschaubilder mit Haarlinie, mindestens 7 rem breit, darunter eine Zeile Beschriftung.

## Do's and Don'ts

### Do:
- **Do** Karten zeigen, wo man etwas erklärt: echte Ausschnitte der Beispiele.
- **Do** Blau für Handlung und aktiven Zustand, nichts sonst.
- **Do** Hell und dunkel mit denselben Rollen pflegen; jede neue Farbe bekommt beide Werte.
- **Do** Texte über die Skills `unslop` und `humanizer` laufen lassen.

### Don't:
- **Don't** einen Balken an einer Kante eines Kastens setzen; ein voller Rahmen mit Tönung genügt.
- **Don't** Eyebrows oder Kicker über Überschriften stellen; die Rolle steht unter dem Titel.
- **Don't** Schatten als Schmuck verwenden.
- **Don't** die Seite von der Suite entfernen: Farben und Inter bleiben in Einklang mit freemapper-core.
