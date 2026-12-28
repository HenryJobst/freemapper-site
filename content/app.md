+++
title = "freemapper-transfer: die App fürs Tablet"
description = "freemapper-transfer holt ein Kartenprojekt vom Rechner auf ein Android-Tablet und schickt die Änderungen aus dem Gelände zurück."
+++

Die Android-App holt ein Projekt von freemapper vom Rechner auf das Tablet. Im Gelände zeichnen Sie mit
[OpenOrienteering Mapper](https://www.openorienteering.org/apps/mapper/), danach schickt die App die geänderten Dateien
zurück. Sie braucht kein Konto und keine Cloud, nur dasselbe WLAN. Sie ist noch experimentell.

<p><a class="button" href="https://github.com/HenryJobst/freemapper-transfer/releases/latest">Zur neuesten Version bei GitHub</a></p>

## Installieren

1. Diese Seite auf dem Tablet öffnen, auf den Knopf tippen und unter „Assets“ die Datei
   `freemapper-transfer-….apk` herunterladen. Sie läuft ab Android 8.
2. Die Datei antippen und dem Browser erlauben, Apps zu installieren.
3. Auf „Installieren“ tippen.

## Benutzen

Am Rechner gibt freemapper ab Version 0.40.0 das Projekt frei:

```sh
freemapper share mein-schulhof
```

Dann in der App auf „Code scannen“ tippen und die Kamera auf den Code am Rechner richten. Alles Weitere steht im
[Handbuch der App](https://github.com/HenryJobst/freemapper-transfer/blob/main/docs/manual/de.md).
