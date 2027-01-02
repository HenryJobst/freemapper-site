+++
title = "freemapper"
template = "program.html"
description = "freemapper makes the starting point of an orienteering map for OpenOrienteering Mapper and OCAD from open geodata."

[extra]
repo = "freemapper"
role = "The starting point of the map"
lead = "freemapper turns the open geodata of a country (Austria, France, Germany, Poland, Spain, Switzerland and more) and OpenStreetMap into a starter project for an orienteering map. What the data show reliably is drawn already; everything else is ready as a template or a candidate."
+++

## What it makes

- A georeferenced map for OpenOrienteering Mapper (`.omap`), on request also for OCAD. Buildings, paved areas,
  paths, stairs, walls, water and other reliable objects are drawn already.
- Templates for mapping: aerial photo, hillshade, slope, local relief and the height of the vegetation.
- What is uncertain (street furniture, many paths, banks and knolls from the terrain, out-of-bounds areas) comes
  as candidates in a map of its own, to check against the aerial photo and in the terrain. The check print draws every
  candidate true to position.
- A training map to print and run on as it is: map and candidates together, cleaned up so that no symbol lies on
  another.
- Permit notes: Kreis, municipality, protected areas, natural monuments, monuments, forest and forest office in
  the map area, and whom one usually asks before an event. A hint, not legal advice.

## Map kinds

| Map | Norm | Scale |
|---|---|---|
| Schoolyard | ISSprOM 2019-2 | 1:1000 |
| Sprint | ISSprOM 2019-2 | 1:500 to 1:8000, usually 1:4000 |
| Forest | ISOM 2017-2 | 1:5000 to 1:25 000, usually 1:15 000 |

Usable are Germany (all 16 states, each with a terrain model), Poland (GUGiK), Czechia (ČÚZK), Austria and Switzerland with Liechtenstein, each with terrain model, aerial photos, buildings and land use. For Austria the terrain model comes from the BEV and the aerial photo from basemap.at; buildings in Tyrol and Vienna come from the state services, elsewhere from the map service of the BEV, with notes on protected areas and monuments. For Switzerland the terrain model, surface model and aerial photo come from swisstopo without a key, the buildings from swissTLM3D, plus notes on protected areas, canton and municipality. Sweden is usable: terrain model, laser point clouds, buildings and aerial photo come from Lantmäteriet (with a free Geotorget account), paths from OpenStreetMap, plus notes on protected areas and monuments; the notes name no administrative units yet. Denmark is usable: terrain model and aerial photo (12.5 cm) come from Datafordeler, buildings, forest and water from GeoDanmark Vektor (with a free Datafordeler key), paths from OpenStreetMap, plus notes on Natura 2000 areas and Fortidsminder (ancient monuments); point clouds are still missing. Finland is usable: terrain model (2 m), aerial photo (25 cm), buildings and land use come from the National Land Survey (Maanmittauslaitos, with a free API key), the vegetation from its laser points, paths from OpenStreetMap, plus notes on Natura 2000 areas, nature reserves and the monuments of the Finnish Heritage Agency; the nDSM is computed from the laser points. Estonia is usable: terrain and surface model (1 m), aerial photo (10 or 20 cm), buildings and land use come from the Land and Spatial Development Board without a key, the vegetation from its laser points, paths from OpenStreetMap, plus notes on protected areas, monuments, county and municipality. France (the mainland and Corsica) is usable: terrain and surface model (LiDAR HD), aerial photo, buildings and land use come from IGN without a key, the vegetation from the LiDAR HD point clouds, paths from OpenStreetMap, plus notes on protected areas, public forests, monuments, region, department and commune. Spain (the mainland, the Balearic and the Canary Islands) is usable: terrain model with 5 m cells and aerial photo from IGN, buildings from the Catastro, paths and land use from OpenStreetMap; permit notes are still missing; you can download the 2 m terrain and surface model yourself. Portugal (the mainland) is usable: aerial photo and land use from the DGT, buildings and paths from OpenStreetMap; you download the 2 m terrain model yourself after a free login at the DGT, and freemapper names the tiles. The Netherlands (European part) are usable: terrain and surface model (AHN), aerial photo, buildings (BAG), land use and roads (BGT) come from PDOK without a key, paths from OpenStreetMap, the vegetation from the AHN laser point clouds, plus notes on Natura 2000 areas, monuments, province and municipality. Belgium is usable (schoolyard, sprint and forest maps in UTM 31N): Flanders with terrain and surface model (DHMV II), aerial photo, buildings (GRB) and, on request, laser point clouds for the vegetation from Digitaal Vlaanderen, Brussels with terrain, aerial photo (5 cm) and buildings from UrbIS, Wallonia with aerial photo and buildings (PICC) from the SPW, paths and land use from OpenStreetMap; you download the terrain of Wallonia (MNT, 50 cm) yourself, and freemapper names the files; point clouds only in Flanders; plus notes on municipality, province, protected areas and heritage. An area may cross the border between regions. Northern Ireland is usable: terrain from the 1 m LiDAR of OpenDataNI where it was flown, elsewhere from the 50 m height model of OSNI with a warning; buildings, paths and land use from OpenStreetMap, no aerial imagery; notes on the council, protected areas and monuments. Emilia-Romagna in Italy is usable: LiDAR terrain (0.5 m, else 5 m) and aerial photo come from the region without a key, buildings, paths and land use from OpenStreetMap; there are no permit notes yet. From the next version, Trentino is added: terrain and surface model (LiDAR 2014) and aerial photo (2015) of the Autonomous Province of Trento without a key, the vegetation from the laser points, buildings, paths and land use from OpenStreetMap; permit notes on protected areas, protected buildings and sites and the municipality. South Tyrol comes with the same version: terrain and surface model (0.5 m in settled areas, else 2.5 m) and aerial photo (2023) of the Autonomous Province of Bolzano without a key, buildings, paths and land use from OpenStreetMap; permit notes on protected areas, drinking water zones, monuments and the municipality; no point clouds yet. Norway is usable: terrain and surface model (0.25 m) come from Kartverket without a key, buildings, paths and land use from OpenStreetMap; there is no aerial photo and no point clouds; notes on protected areas, county and municipality.
How good the map gets depends on the data of the country or region;
the [manual](@/handbuch/freemapper/_index.md) names them for each, the
[examples](@/beispiele.md) show a sprint and a forest map
for Austria, Belgium, Czechia, Denmark, England, Estonia, Finland, France, Germany, Italy, the Netherlands, Northern Ireland, Norway, Poland, Portugal, Scotland, Spain, Sweden, Switzerland and Wales.
In Great Britain, freemapper makes schoolyard, sprint and forest maps from official LiDAR and OpenStreetMap. Maps come without aerial imagery.

The program texts come in German, English and Polish and in 18 more languages (Czech, Danish, Spanish, Estonian,
Finnish, French, Hungarian, Italian, Lithuanian, Latvian, Norwegian, Dutch, Portuguese, Russian, Slovak, Slovenian,
Swedish and Ukrainian). These are machine-drafted and not read by native speakers. Set the language with `--lang` or
`FREEMAPPER_LANG`.

## Install

Download the archive for your system below and unpack it. The folder holds the program `freemapper` (on Windows
`freemapper.exe`) with the manual and the licence.

- macOS starts a program from the internet only once the quarantine flag is gone:
  `xattr -d com.apple.quarantine freemapper`
- Windows shows "Windows protected your PC" on the first start: *More info* → *Run anyway*.
- On Linux, freemapper runs on any distribution.

`freemapper --version` shows that it worked. Later, `freemapper update` fetches the newest version.

## The first map

```sh
freemapper init schoolyard --place "Clara-Zetkin-Schule Strausberg" --kind schoolyard
freemapper run schoolyard --pdf --training
```

To draw the area on a map instead, `freemapper select schoolyard` opens the area page in the browser, and `freemapper gui schoolyard` opens the desktop
app, without a browser. An AI
assistant such as Claude or Codex can install and run freemapper itself; its instructions are in
[AGENTS.md](https://github.com/HenryJobst/freemapper/blob/main/AGENTS.md).

## To the tablet and back

`freemapper share` and the app [freemapper-transfer](@/freemapper-transfer.md) take the project to an Android tablet and bring the changes made in
the terrain back. This is only for going on in OpenOrienteering Mapper; the OCAD file is edited on mobile
devices with the OCAD App instead.

## Going on in Gratic

To edit the map in the browser, open it in the map editor [Gratic](https://gratic.app) with *Open in Gratic* on the area
page or in the desktop app. You need an account there. Nothing is sent before *Accept* in Gratic, and only the base map
goes, without candidates and templates; what you change in Gratic does not come back to the project folder. The
[manual](/handbuch/freemapper/14-working-on-later/#going-on-in-gratic) has the steps.
