+++
title = "freemapper-transfer"
template = "program.html"
description = "freemapper-transfer holt ein Kartenprojekt vom Rechner auf ein Android-Tablet und schickt die Änderungen aus dem Gelände zurück."
aliases = ["app"]

[extra]
repo = "freemapper-transfer"
role = "Aufs Tablet und zurück"
lead = "Die Android-App freemapper-transfer holt ein Projekt von freemapper auf das Tablet und bringt die Änderungen aus dem Gelände wieder auf den Rechner. Sie ist noch experimentell."
download_note = "Die App läuft ab Android 8. Die Prüfsumme zeigt, dass die Datei unverändert angekommen ist."
+++

## Was sie macht

- Sie verbindet sich über einen QR-Code mit dem Rechner. Ohne Kamera genügen Adresse und sechsstelliger Code.
- Sie legt das Projekt mit Karte, Luftbild und allen Vorlagen dort ab, wo
  [OpenOrienteering Mapper](https://www.openorienteering.org/apps/mapper/) seine Karten sucht. Gezeichnet wird in Mapper.
- Sie schickt nur die geänderten und neuen Dateien zurück, auch GPS-Tracks und Fotos.
- Wurde die Karte inzwischen auch am Rechner geändert, bleiben beide Fassungen erhalten.

Sie braucht weder Konto noch Cloud: Rechner und Tablet müssen nur im selben Netz sein.

## Installieren

1. `freemapper.de/app` auf dem Tablet öffnen und unten die APK-Datei herunterladen.
2. Die Datei antippen und dem Browser beim ersten Mal erlauben, Apps zu installieren.
3. Auf „Installieren“ tippen.

## Die erste Übertragung

Am Rechner gibt freemapper ab Version 0.40.0 das Projekt frei:

```sh
freemapper share mein-schulhof
```

In der App auf „Code scannen“ tippen, die Kamera auf den Code am Rechner richten und das Projekt holen.
