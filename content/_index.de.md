+++
title = "Orientierungslaufkarten aus offenen Daten"
template = "index.html"

[extra]
lead = "Die freemapper-Suite zeichnet aus amtlichen Geodaten und aus OpenStreetMap den Ausgangsstand einer OL-Karte, legt die Bahnen und druckt die Kartenblätter. Sie arbeitet in 18 Ländern Europas. Freie Software für Windows, macOS und Linux."
cta_download = "freemapper herunterladen"
cta_examples = "Beispiele ansehen"
image_alt = "Trainingskarte des Viktoriaparks in Berlin-Kreuzberg: Gebäude grau, Parkflächen gelb und weiß, Privatgelände olivgrün, Wege und Treppen, Höhenlinien braun"
image_caption = "Trainingskarte Viktoriapark, Berlin-Kreuzberg, Sprint 1:4000. freemapper hat sie aus offenen Daten erzeugt; ein Klick öffnet das PDF zum Drucken."
programs_title = "So arbeiten die Programme zusammen"
steps = [
  { repo = "freemapper", text = "erzeugt aus den amtlichen Daten des Landes den Ausgangsstand der Karte." },
  { repo = "freemapper-transfer", text = "bringt sie zum Kartieren aufs Tablet und die Änderungen zurück. Das gilt für die Weiterbearbeitung mit OpenOrienteering Mapper; die erzeugte OCAD-Datei bearbeitet man mobil stattdessen mit der OCAD App weiter." },
  { repo = "freemapper-courseplan", text = "legt die Bahnen auf der fertigen Karte." },
  { repo = "freemapper-print", text = "druckt ein Kartenblatt je Bahn." },
]
video_title = "Von offenen Daten zum Kartenblatt in 80 Sekunden"
video_text = """
Das Video zeigt fünf Schritte an einer Karte des Parks Sanssouci in Potsdam: freemapper erzeugt die Grundkarte, freemapper-transfer bringt sie aufs Tablet, Sie zeichnen in OpenOrienteering Mapper, die Änderungen kommen zurück auf den Computer, und freemapper-print macht daraus das Kartenblatt. Das Video hat keinen Ton, die Texte darin sind englisch.

Die Änderungen sind ein Beispiel; niemand hat diese Karte im Gelände geprüft. Wartezeiten sind herausgeschnitten. freemapper-print ist noch eine Vorschau.
"""
video_label = "Video ohne Ton: fünf Schritte an einer Karte des Parks Sanssouci, von der Grundkarte über das Tablet bis zum gedruckten Blatt"
video_credit = "Karte: © OpenStreetMap contributors, ODbL | © GeoBasis-DE/LGB 2025, dl-de/by-2-0 [Daten geändert] | Landeshauptstadt Potsdam, Bäume der Stadtkarte, dl-de/zero-2-0"
states_title = "Für welche Orte?"
states_text = "freemapper nutzt die offenen Geodaten eines Landes: Gebäude und Nutzung aus dem Kataster, Geländemodell, Luftbild und Oberflächenmodell, soweit das Land sie bereitstellt. Dazu kommt OpenStreetMap. Nutzbar sind Belgien, Dänemark, Deutschland (alle 16 Bundesländer), Estland, Finnland, Frankreich (Mutterland und Korsika), Großbritannien, Italien (die Emilia-Romagna und, ab der nächsten Version, Südtirol und das Trentino), Liechtenstein, die Niederlande, Nordirland, Norwegen, Österreich, Polen, Portugal, Schweden, die Schweiz, Spanien und Tschechien. Die Datenquellen je Land nennt das Handbuch."
states = ["Belgien*", "Dänemark*", "Deutschland*", "Estland*", "Finnland*", "Frankreich", "Großbritannien*", "Italien: Emilia-Romagna, Südtirol, Trentino*", "Liechtenstein", "Niederlande*", "Nordirland*", "Norwegen*", "Österreich*", "Polen", "Portugal*", "Schweden*", "Schweiz", "Spanien*", "Tschechien"]
states_missing = "* Einschränkungen. Belgien: das Gelände der Wallonie lädt man selbst herunter; Punktwolken nur in Flandern und nur auf Wunsch. Dänemark: nötig ist ein kostenloser Datafordeler-Schlüssel; keine Punktwolken, Genehmigungshinweise nur zu Natura-2000-Gebieten und Fortidsminder. Estland: außerhalb der Ortschaften lädt die erste Karte ein Luftbildblatt von 170 bis 350 MB. Finnland: nötig ist ein kostenloser API-Schlüssel des Maanmittauslaitos; Genehmigungshinweise ohne Gemeinden. Italien: nur die Emilia-Romagna, Südtirol und das Trentino; Genehmigungshinweise nur für Südtirol und das Trentino (ab der nächsten Version). Emilia-Romagna: wo das 0,5-m-Gelände fehlt, gilt ein 5-m-Modell, ein offenes Luftbild gibt es nicht überall; kein Oberflächenmodell, keine Punktwolken. Südtirol: 0,5-m-Gelände nur im Siedlungsgebiet, sonst 2,5 m; keine Punktwolken. Trentino: Höhenmodelle von 2014 und Luftbild von 2015. Großbritannien: kein Luftbild, Gebäude nur aus OpenStreetMap; wo LiDAR fehlt, nur grobes 50-m-Gelände. Niederlande: die erste Karte lädt den OpenStreetMap-Auszug des Landes (1,35 GB), und die Punktwolken brauchen Minuten je km². Nordirland: kein Luftbild, Gebäude nur aus OpenStreetMap; abseits der LiDAR-Gebiete nur grobes 50-m-Gelände. Norwegen: kein Luftbild (dafür braucht es ein Konto, das eine Privatperson nicht bekommt), keine Punktwolken; Gebäude, Wege und Landnutzung aus OpenStreetMap; die Genehmigungshinweise nennen keine Lage von Denkmälern. Österreich: Denkmäler nur als allgemeiner Hinweis, ohne ihre Lage. Portugal: das Geländemodell lädt man nach einer Anmeldung selbst herunter; kein Oberflächenmodell, keine Genehmigungshinweise. Schweden: nötig ist ein kostenloses Geotorget-Konto; die Genehmigungshinweise nennen noch keine Verwaltungseinheiten. Spanien: Gelände mit 5 m Auflösung; 2-m-Gelände und Oberflächenmodell lädt man optional selbst herunter. Keine Genehmigungshinweise."
ai_title = "Mit einem KI-Assistenten"
ai_text = "freemapper lässt sich auch von einem KI-Assistenten wie Claude oder Codex installieren und bedienen, über die Kommandozeile oder als MCP-Server. Man sagt, welche Karte man braucht und für welchen Ort; der Assistent legt das Projekt an und erzeugt die Karte. Die Anleitung für den Assistenten steht in [AGENTS.md](https://github.com/HenryJobst/freemapper/blob/main/AGENTS.md)."
free_title = "Freie Software"
free_text = "Alle Programme sind freie Software unter der AGPL-3.0-or-later, der Quelltext liegt auf [GitHub](https://github.com/HenryJobst). Die Karten tragen die Quellenangaben, die die Lizenzen der Daten verlangen. Behalten Sie sie bei, wenn Sie eine Karte weitergeben. Wenn freemapper Ihnen nützt, können Sie die Entwicklung [unterstützen](/de/unterstuetzen/)."

[[extra.programs]]
repo = "freemapper"
role = "Der Ausgangsstand der Karte"
text = "Zeichnet Gebäude, Wege, befestigte Flächen und alles andere, was die Daten sicher zeigen, und legt Luftbild, Schummerung, Hangneigung und Vegetationshöhen als Vorlagen dazu. Was unsicher ist, kommt als Kandidat zum Prüfen. Schulhof-, Sprint- und Waldkarten für OpenOrienteering Mapper und OCAD, auf Wunsch mit einer Trainingskarte zum Drucken und Hinweisen zu Genehmigungen."

[[extra.programs]]
repo = "freemapper-transfer"
role = "Aufs Tablet und zurück"
text = "Eine Android-App für das Kartieren im Gelände: Sie holt das Projekt vom Rechner, gezeichnet wird in OpenOrienteering Mapper, und die Änderungen kommen über dasselbe WLAN zurück. Ohne Konto und ohne Cloud."

[[extra.programs]]
repo = "freemapper-courseplan"
role = "Bahnen legen"
text = "Ein Editor im Browser für die Bahnen auf der fertigen Karte. Er prüft sie gegen die Wettkampfbestimmungen, gleicht mit Purple Pen ab und gibt IOF-XML 3.0 für die Auswertung aus."
state = "In Arbeit, vieles schon nutzbar"

[[extra.programs]]
repo = "freemapper-print"
role = "Kartenblätter drucken"
text = "Macht aus der fertigen Karte und den Bahnen die druckfertigen Blätter, eines je Bahn: ein Vektor-PDF im exakten Maßstab, mit Bahnaufdruck, Postenbeschreibung und Quellenangaben."
+++
