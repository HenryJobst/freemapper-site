+++
title = "freemapper"
template = "program.html"
description = "freemapper macht aus offenen Geodaten den Ausgangsstand einer OL-Karte für OpenOrienteering Mapper und OCAD."

[extra]
repo = "freemapper"
role = "Der Ausgangsstand der Karte"
lead = "freemapper macht aus den offenen Geodaten eines Landes (Deutschland, Frankreich, Österreich, Polen, die Schweiz, Spanien und weitere) und aus OpenStreetMap ein Startprojekt für eine OL-Karte. Was die Daten sicher zeigen, ist schon gezeichnet; alles andere liegt als Vorlage oder Kandidat bereit."
+++

## Was es macht

- Eine georeferenzierte Karte für OpenOrienteering Mapper (`.omap`), auf Wunsch auch für OCAD. Gebäude, befestigte
  Flächen, Wege, Treppen, Mauern, Gewässer und andere verlässliche Objekte sind schon gezeichnet.
- Vorlagen zum Kartieren: Luftbild, Schummerung, Hangneigung, lokales Relief und die Höhe der Vegetation.
- Was unsicher ist (Stadtmobiliar, viele Wege, Böschungen und Kuppen aus dem Gelände, Sperrgebiete), liegt als
  Kandidat in einer eigenen Karte zum Prüfen gegen das Luftbild und im Gelände. Der Prüfausdruck zeichnet alle
  Kandidaten lagetreu.
- Eine Trainingskarte zum Drucken und Laufen, wie sie ist: Karte und Kandidaten zusammen, so aufgeräumt, dass
  kein Symbol auf einem anderen liegt.
- Hinweise zu Genehmigungen: Kreis, Gemeinde, Schutzgebiete, Naturdenkmale, Denkmale, Wald und Forstverwaltung
  im Kartengebiet und wen man vor einer Veranstaltung meist fragt. Ein Hinweis, keine Rechtsauskunft.

## Kartenarten

| Karte | Norm | Maßstab |
|---|---|---|
| Schulhof | ISSprOM 2019-2 | 1:1000 |
| Sprint | ISSprOM 2019-2 | 1:500 bis 1:8000, meist 1:4000 |
| Wald | ISOM 2017-2 | 1:5000 bis 1:25 000, meist 1:15 000 |

Nutzbar sind Deutschland (alle 16 Bundesländer, jedes mit Geländemodell), Polen (GUGiK), Tschechien (ČÚZK), Österreich und die Schweiz mit Liechtenstein, jeweils mit Höhenmodell, Luftbild, Gebäuden und Landnutzung. Bei Österreich kommen das Höhenmodell vom BEV und das Luftbild von basemap.at; Gebäude in Tirol und Wien stammen aus den Landesdiensten, sonst aus dem Kartendienst des BEV, dazu Hinweise zu Schutzgebieten und Denkmälern. Bei der Schweiz kommen Geländemodell, Oberflächenmodell und Luftbild von der swisstopo ohne Schlüssel, die Gebäude aus swissTLM3D, dazu Hinweise zu Schutzgebieten, Kanton und Gemeinde. Schweden ist nutzbar: Geländemodell, Laserpunktwolken, Gebäude und Luftbild kommen von der Lantmäteriet (mit einem kostenlosen Geotorget-Konto), die Wege aus OpenStreetMap, dazu Hinweise zu Schutzgebieten und Denkmälern; Verwaltungseinheiten nennen die Hinweise noch nicht. Dänemark ist nutzbar: Geländemodell und Luftbild (12,5 cm) kommen von Datafordeler, Gebäude, Wald und Gewässer aus GeoDanmark Vektor (mit einem kostenlosen Datafordeler-Schlüssel), die Wege aus OpenStreetMap, dazu Hinweise zu Natura-2000-Gebieten und Fortidsminder; Punktwolken fehlen noch. Finnland ist nutzbar: Geländemodell (2 m), Luftbild (25 cm), Gebäude und Landnutzung kommen vom Maanmittauslaitos (mit einem kostenlosen API-Schlüssel), die Vegetation aus dessen Laserpunkten, die Wege aus OpenStreetMap, dazu Hinweise zu Natura-2000-Gebieten, Naturschutzgebieten und Denkmälern des Museovirasto; den nDOM rechnet freemapper aus den Laserpunkten. Estland ist nutzbar: Gelände- und Oberflächenmodell (1 m), Luftbild (10 oder 20 cm), Gebäude und Landnutzung kommen ohne Schlüssel vom Maa- ja Ruumiamet, die Vegetation aus dessen Laserpunkten, die Wege aus OpenStreetMap, dazu Hinweise zu Schutzgebieten, Denkmälern, Landkreis und Gemeinde. Frankreich (Mutterland und Korsika) ist nutzbar: Gelände- und Oberflächenmodell (LiDAR HD), Luftbild, Gebäude und Landnutzung kommen ohne Schlüssel vom IGN, die Vegetation aus den LiDAR-HD-Punktwolken, die Wege aus OpenStreetMap, dazu Hinweise zu Schutzgebieten, Staatswald, Denkmälern, Region, Département und Gemeinde. Spanien (Festland, Balearen und Kanaren) ist nutzbar: Geländemodell mit 5-m-Zellen und Luftbild vom IGN, Gebäude vom Catastro, Wege und Landnutzung aus OpenStreetMap; Genehmigungshinweise fehlen noch; das 2-m-Gelände und das Oberflächenmodell lädt man auf Wunsch selbst herunter. Portugal (Festland) ist nutzbar: Luftbild und Landnutzung von der DGT, Gebäude und Wege aus OpenStreetMap; das 2-m-Geländemodell lädt man nach einer kostenlosen Anmeldung bei der DGT selbst herunter, freemapper nennt die Kacheln. Die Niederlande (europäischer Teil) sind nutzbar: Gelände- und Oberflächenmodell (AHN), Luftbild, Gebäude (BAG), Landnutzung und Straßen (BGT) kommen ohne Schlüssel von PDOK, die Wege aus OpenStreetMap, die Vegetation aus den Laserpunktwolken des AHN, dazu Hinweise zu Natura-2000-Gebieten, Denkmälern, Provinz und Gemeinde. Belgien ist nutzbar (Schulhof-, Sprint- und Waldkarten in UTM 31N): Flandern mit Gelände- und Oberflächenmodell (DHMV II), Luftbild, Gebäuden (GRB) und auf Wunsch Laserpunktwolken für die Vegetation von Digitaal Vlaanderen, Brüssel mit Gelände, Luftbild (5 cm) und Gebäuden von UrbIS, die Wallonie mit Luftbild und Gebäuden (PICC) vom SPW, Wege und Landnutzung aus OpenStreetMap; das Gelände der Wallonie (MNT, 50 cm) lädt man selbst herunter, freemapper nennt die Dateien; Punktwolken nur in Flandern; dazu Hinweise zu Gemeinde, Provinz, Schutzgebieten und Kulturerbe. Eine Fläche darf über Regionsgrenzen reichen. Nordirland ist nutzbar: Gelände aus dem 1-m-LiDAR von OpenDataNI, wo es beflogen wurde, sonst aus dem 50-m-Höhenmodell der OSNI mit einer Warnung; Gebäude, Wege und Landnutzung aus OpenStreetMap, kein Luftbild; Hinweise zu Council, Schutzgebieten und Denkmälern. In Italien ist die Emilia-Romagna nutzbar: LiDAR-Gelände (0,5 m, sonst 5 m) und Luftbild kommen ohne Schlüssel von der Region, Gebäude, Wege und Landnutzung aus OpenStreetMap; es gibt noch keine Genehmigungshinweise. Ab der nächsten Version kommt das Trentino dazu: Gelände- und Oberflächenmodell (LiDAR 2014) und Luftbild (2015) der Autonomen Provinz Trient ohne Schlüssel, die Vegetation aus den Laserpunkten, Gebäude, Wege und Landnutzung aus OpenStreetMap; dazu Genehmigungshinweise zu Schutzgebieten, geschützten Bauten und Stätten und zur Gemeinde. Mit derselben Version kommt Südtirol dazu: Gelände- und Oberflächenmodell (0,5 m im Siedlungsgebiet, sonst 2,5 m) und Luftbild (2023) der Autonomen Provinz Bozen ohne Schlüssel, Gebäude, Wege und Landnutzung aus OpenStreetMap; dazu Genehmigungshinweise zu Schutzgebieten, Trinkwasserschutzgebieten, Denkmälern und zur Gemeinde; noch ohne Punktwolken. Norwegen ist nutzbar: Gelände- und Oberflächenmodell (0,25 m) kommen ohne Schlüssel von Kartverket, Gebäude, Wege und Landnutzung aus OpenStreetMap; es gibt kein Luftbild und keine Punktwolken; Hinweise zu Schutzgebieten, Fylke und Kommune.
Wie gut die Karte wird, hängt von den Daten des Landes oder der Region ab; das [Handbuch](@/handbuch/freemapper/_index.de.md) nennt sie für
jedes einzeln, die [Beispiele](@/beispiele.de.md) zeigen je
eine Sprint- und eine Waldkarte für Belgien, Dänemark, Deutschland, England, Estland, Finnland, Frankreich, Italien, die Niederlande, Nordirland, Norwegen, Österreich, Polen, Portugal, Schottland, Schweden, die Schweiz, Spanien, Tschechien und Wales.
In Großbritannien erstellt freemapper Schulhof-, Sprint- und Waldkarten aus amtlichem LiDAR und OpenStreetMap. Luftbilder sind nicht eingebunden.

Die Programmtexte gibt es auf Deutsch, Englisch und Polnisch und in 18 weiteren Sprachen (Tschechisch, Dänisch, Spanisch,
Estnisch, Finnisch, Französisch, Ungarisch, Italienisch, Litauisch, Lettisch, Norwegisch, Niederländisch, Portugiesisch,
Russisch, Slowakisch, Slowenisch, Schwedisch und Ukrainisch). Diese sind maschinell entworfen und nicht von
Muttersprachlern gelesen. Die Sprache stellt man mit `--lang` oder `FREEMAPPER_LANG` ein.

## Installieren

Unten das Archiv für Ihr System herunterladen und auspacken. Im Ordner liegt das Programm `freemapper`
(unter Windows `freemapper.exe`) mit Handbuch und Lizenz.

- macOS startet ein Programm aus dem Internet erst, wenn die Quarantäne-Markierung weg ist:
  `xattr -d com.apple.quarantine freemapper`
- Windows zeigt beim ersten Start „Der Computer wurde durch Windows geschützt“: *Weitere Informationen* →
  *Trotzdem ausführen*.
- Unter Linux läuft freemapper auf jeder Distribution.

`freemapper --version` zeigt, ob alles geklappt hat. Später holt `freemapper update` die neueste Version.

## Die erste Karte

```sh
freemapper init schulhof --place "Clara-Zetkin-Schule Strausberg" --kind schoolyard
freemapper run schulhof --pdf --training
```

Wer das Gebiet lieber auf einer Karte zeichnet, öffnet mit `freemapper select schulhof` die Gebietsseite im Browser oder mit `freemapper gui schulhof` die
Desktop-Anwendung, ohne Browser.
Ein KI-Assistent wie Claude oder Codex kann freemapper auch selbst installieren und bedienen; die Anleitung für ihn
steht in [AGENTS.md](https://github.com/HenryJobst/freemapper/blob/main/AGENTS.md).

## Aufs Tablet und zurück

Mit `freemapper share` und der App [freemapper-transfer](@/freemapper-transfer.de.md) kommt das Projekt auf ein Android-Tablet, und die
Änderungen aus dem Gelände kommen zurück. Das gilt nur für die Weiterbearbeitung mit OpenOrienteering Mapper; die OCAD-Datei bearbeitet man
mobil stattdessen mit der OCAD App weiter.

## In Gratic weiterzeichnen

Wer die Karte im Browser bearbeiten will, öffnet sie auf der Gebietsseite oder in der Desktop-Anwendung mit
*In Gratic öffnen* im Karteneditor [Gratic](https://gratic.app). Dafür braucht man dort ein Konto. Gesendet wird erst
nach *Accept* in Gratic, und nur die Grundkarte ohne Kandidaten und Vorlagen; was man in Gratic ändert, kommt nicht in
den Projektordner zurück. Die Schritte stehen im [Handbuch](/de/handbuch/freemapper/14-spater-weiterarbeiten/#in-gratic-weiterzeichnen).
