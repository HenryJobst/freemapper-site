+++
title = "freemapper-transfer"
template = "program.html"
description = "freemapper-transfer holt ein Kartenprojekt vom Rechner auf ein Android-Tablet und schickt die Änderungen aus dem Gelände zurück."
aliases = ["de/app"]

[extra]
repo = "freemapper-transfer"
role = "Aufs Tablet und zurück"
lead = "Die Android-App freemapper-transfer holt ein Projekt von freemapper auf das Tablet und bringt die Änderungen aus dem Gelände wieder auf den Rechner."
download_note = "Die App läuft ab Android 8. Die Prüfsumme zeigt, dass die Datei unverändert angekommen ist."
+++

## Was sie macht

- Sie verbindet sich über einen QR-Code mit dem Rechner. Ohne Kamera genügen Adresse und sechsstelliger Code.
- Sie legt das Projekt mit Karte, Luftbild und allen Vorlagen dort ab, wo
  [OpenOrienteering Mapper](https://www.openorienteering.org/apps/mapper/) seine Karten sucht. Gezeichnet wird in Mapper.
- Sie schickt nur die geänderten und neuen Dateien zurück, auch GPS-Tracks und Fotos.
- Wurde die Karte inzwischen auch am Rechner geändert, bleiben beide Fassungen erhalten.

Sie braucht weder Konto noch Cloud: Rechner und Tablet müssen nur im selben Netz sein.

Die App ist nur für die Weiterbearbeitung mit OpenOrienteering Mapper gedacht. Die erzeugte OCAD-Datei
bearbeitet man mobil stattdessen mit der OCAD App weiter.

## Installieren

1. Falls noch nicht geschehen, [OpenOrienteering Mapper](https://github.com/OpenOrienteering/mapper/releases/latest) auf dem Tablet
   installieren. Auf fast alle Tablets passt die Datei mit `Android-arm64-v8a.apk` am Ende.
2. `freemapper.de/de/app` auf dem Tablet öffnen und unten die APK-Datei herunterladen.
3. Die Datei antippen und dem Browser beim ersten Mal erlauben, Apps zu installieren.
4. Auf „Installieren“ tippen, die App öffnen und den Ordner `OOMapper` wählen.

Das [Handbuch](@/handbuch/freemapper-transfer/_index.de.md) zeigt jeden Schritt mit Bildern und hilft, wenn die Installation
nicht klappt.

## Die erste Übertragung

Am Rechner gibt freemapper ab Version 0.40.0 das Projekt frei:

```sh
freemapper share mein-schulhof
```

In der App auf „Code scannen“ tippen, die Kamera auf den Code am Rechner richten und das Projekt holen. Der Code steht im Browser und im Terminal.
