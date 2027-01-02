+++
title = "Orienteering maps from open data"
template = "index.html"

[extra]
lead = "The freemapper suite draws the starting point of an orienteering map from official geodata and from OpenStreetMap, sets the courses and prints the map sheets. It works in 18 countries of Europe. Free software for Windows, macOS and Linux."
cta_download = "Download freemapper"
cta_examples = "See the examples"
image_alt = "Training map of Viktoriapark in Berlin-Kreuzberg: buildings grey, park areas yellow and white, private ground olive green, paths and stairs, contours brown"
image_caption = "Training map of Viktoriapark, Berlin-Kreuzberg, sprint 1:4000. freemapper made it from open data; click for the PDF to print."
programs_title = "How the programs work together"
steps = [
  { repo = "freemapper", text = "makes the starting point of the map from the official data of the country." },
  { repo = "freemapper-transfer", text = "takes it to the tablet for mapping and brings the changes back. This is for going on in OpenOrienteering Mapper; the generated OCAD file is edited on mobile devices with the OCAD App instead." },
  { repo = "freemapper-courseplan", text = "sets the courses on the finished map." },
  { repo = "freemapper-print", text = "prints one map sheet per course." },
]
video_title = "From open data to the sheet in 80 seconds"
video_text = """
The video shows five steps with a map of Sanssouci Park in Potsdam: freemapper makes the base map, freemapper-transfer takes it to the tablet, you draw in OpenOrienteering Mapper, the changes come back to the computer, and freemapper-print makes the sheet. It has no sound.

The edits are an example; nobody has checked this map in the terrain. The video leaves out the waiting times. freemapper-print is still a preview.
"""
video_label = "Video without sound: five steps with a map of Sanssouci Park, from the base map over the tablet to the printed sheet"
video_credit = "Map: © OpenStreetMap contributors, ODbL | © GeoBasis-DE/LGB 2025, dl-de/by-2-0 [data edited] | Landeshauptstadt Potsdam, Bäume der Stadtkarte, dl-de/zero-2-0"
states_title = "For which places?"
states_text = "freemapper uses the open geodata of a country: buildings and land use from the cadastre, terrain model, aerial photos and surface model, as far as the country provides them. OpenStreetMap comes on top. Usable are Austria, Belgium, Czechia, Denmark, Estonia, Finland, France (the mainland and Corsica), Germany (all 16 states), Great Britain, Italy (Emilia-Romagna and, from the next version, South Tyrol and Trentino), Liechtenstein, the Netherlands, Northern Ireland, Norway, Poland, Portugal, Spain, Sweden and Switzerland. The manual names the data sources of each country."
states = ["Austria*", "Belgium*", "Czechia", "Denmark*", "Estonia*", "Finland*", "France", "Germany*", "Great Britain*", "Italy: Emilia-Romagna, South Tyrol, Trentino*", "Liechtenstein", "Netherlands*", "Northern Ireland*", "Norway*", "Poland", "Portugal*", "Spain*", "Sweden*", "Switzerland"]
states_missing = "* Limitations. Austria: monuments only as a general hint, without their position. Belgium: you download the terrain of Wallonia yourself; point clouds only in Flanders and only on request. Denmark: a free Datafordeler key is needed; no point clouds, permit notes only for Natura 2000 areas and Fortidsminder (ancient monuments). Estonia: outside built-up areas the first map downloads an aerial photo sheet of 170 to 350 MB. Finland: a free API key of the National Land Survey is needed; permit notes without municipalities. Italy: only Emilia-Romagna, South Tyrol and Trentino; permit notes only for South Tyrol and Trentino (from the next version). Emilia-Romagna: where the 0.5 m terrain is missing, a 5 m model is used, and there is no open aerial photo everywhere; no surface model, no point clouds. South Tyrol: 0.5 m terrain only in settled areas, 2.5 m elsewhere; no point clouds. Trentino: height models of 2014 and aerial photo of 2015. Great Britain: no aerial imagery, buildings only from OpenStreetMap; where LiDAR is missing, only coarse 50 m terrain. Netherlands: the first map downloads the country's OpenStreetMap extract (1.35 GB), and the point clouds take minutes per km². Northern Ireland: no aerial imagery, buildings only from OpenStreetMap; away from the LiDAR areas only coarse 50 m terrain. Norway: no aerial imagery (it needs an account a private person cannot get), no point clouds; buildings, paths and land use from OpenStreetMap; the permit notes give no position of monuments. Portugal: you download the terrain model yourself after logging in; no surface model, no permit notes. Spain: terrain at 5 m resolution; you can download a 2 m terrain and surface model yourself. No permit notes. Sweden: a free Geotorget account is needed; the permit notes name no administrative units yet."
ai_title = "With an AI assistant"
ai_text = "An AI assistant such as Claude or Codex can install and run freemapper, from the command line or as an MCP server. You say which map you need and for which place; the assistant sets up the project and makes the map. Its instructions are in [AGENTS.md](https://github.com/HenryJobst/freemapper/blob/main/AGENTS.md)."
free_title = "Free software"
free_text = "All programs are free software under the AGPL-3.0-or-later; the source is on [GitHub](https://github.com/HenryJobst). The maps carry the credit lines the data licences require. Keep them when you pass a map on. If freemapper is useful to you, you can [support its development](/support/)."

[[extra.programs]]
repo = "freemapper"
role = "The starting point of the map"
text = "Draws buildings, paths, paved areas and everything else the data show reliably, and adds aerial photo, hillshade, slope and vegetation height as templates. What is uncertain comes as a candidate to check. Schoolyard, sprint and forest maps for OpenOrienteering Mapper and OCAD, on request with a training map to print and permit notes."

[[extra.programs]]
repo = "freemapper-transfer"
role = "To the tablet and back"
text = "An Android app for mapping in the terrain: it fetches the project from the computer, you draw in OpenOrienteering Mapper, and the changes come back over the same Wi-Fi. No account and no cloud."

[[extra.programs]]
repo = "freemapper-courseplan"
role = "Setting courses"
text = "An editor in the browser for the courses on the finished map. It checks them against the competition rules, syncs with Purple Pen and writes IOF XML 3.0 for the results software."
state = "In progress, much of it usable"

[[extra.programs]]
repo = "freemapper-print"
role = "Printing map sheets"
text = "Turns the finished map and the courses into print-ready sheets, one per course: a vector PDF at exact scale, with course overprint, control descriptions and credit lines."
+++
