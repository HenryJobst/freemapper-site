"""Reads the two example tables (sprint, forest) of freemapper's examples/README.md and README.en.md and writes the
gallery data. Usage: examples.py <examples dir> <json out> <image out dir>."""

import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

ROW = re.compile(
    r'^\| <a href="(?P<dir>[^/"]+)/preview\.webp">.*?</a><br>(?P<links>.*?) \| (?P<state>[^|]+?) \| '
    r'\[(?P<title>[^\]]+)\]\([^)]*\): (?P<desc>.*?) \| (?P<objects>\d+) \| (?P<candidates>\d+) \| (?P<symbols>\d+) \|$'
)
INTL_ROW = re.compile(
    r'^\| <a href="(?P<dir>[^/"]+)/preview\.webp">.*?</a><br>(?P<links>.*?) \| (?P<kind>[^|]+?) \| '
    r'\[(?P<title>[^\]]+)\]\([^)]*\): (?P<desc>.*?) \| (?P<objects>\d+) \| (?P<candidates>\d+) \| (?P<symbols>\d+) \|$'
)
MTBO_ROW = re.compile(
    r'^\| <a href="(?P<dir>[^/"]+)/preview\.webp">.*?</a><br>(?P<links>.*?) \| [^|]+? \| '
    r'\[(?P<title>[^\]]+)\]\([^)]*\): (?P<desc>.*?) \| *(?P<objects>\d+) \| *(?P<candidates>\d+) \| *(?P<symbols>\d+) \|$'
)
LINK = re.compile(r'<a href="[^/"]+/(?P<file>[^"]+\.pdf)">(?P<label>[^<]+)</a>')


# Directory prefix of an example outside Germany -> (id, German name, English name). A prefix that is not listed stops the
# script, so a new country is noticed. The names must equal the headings of international.md and international.en.md.
COUNTRIES = {
    "belgium": ("belgium", "Belgien", "Belgium"),
    "cesko": ("czechia", "Tschechien", "Czechia"),
    "denmark": ("denmark", "Dänemark", "Denmark"),
    "england": ("england", "England", "England"),
    "estonia": ("estonia", "Estland", "Estonia"),
    "finland": ("finland", "Finnland", "Finland"),
    "france": ("france", "Frankreich", "France"),
    "italy": ("italy", "Italien", "Italy"),
    "netherlands": ("netherlands", "Niederlande", "Netherlands"),
    "northern-ireland": ("northern-ireland", "Nordirland", "Northern Ireland"),
    "norway": ("norway", "Norwegen", "Norway"),
    "oesterreich": ("austria", "Österreich", "Austria"),
    "polska": ("poland", "Polen", "Poland"),
    "portugal": ("portugal", "Portugal", "Portugal"),
    "schweiz": ("switzerland", "Schweiz", "Switzerland"),
    "scotland": ("scotland", "Schottland", "Scotland"),
    "spain": ("spain", "Spanien", "Spain"),
    "sverige": ("sweden", "Schweden", "Sweden"),
    "wales": ("wales", "Wales", "Wales"),
}
GERMANY = ("germany", "Deutschland", "Germany")


def sort_key(name: str) -> str:
    """Alphabetical order without the umlaut dots, so that Österreich stands among the O."""
    plain = unicodedata.normalize("NFKD", name.replace("ß", "ss")).encode("ascii", "ignore").decode()
    return plain.casefold()


def country_of(directory: str, de_state: str, en_state: str) -> tuple[str, str, str]:
    """The country of an example outside Germany, by the longest directory prefix; the heading must agree with the table."""
    for prefix in sorted(COUNTRIES, key=len, reverse=True):
        if directory.startswith(prefix + "-"):
            entry = COUNTRIES[prefix]
            if (entry[1], entry[2]) != (de_state, en_state):
                sys.exit(f"{directory}: heading {de_state}/{en_state} differs from the table entry {entry[1]}/{entry[2]}")
            return entry
    sys.exit(f"unknown country prefix in {directory}: add it to COUNTRIES")


def by_country(data: dict) -> dict:
    """One entry per country with its sprint and forest examples, and the order of the countries in each language.
    Germany keeps the order of the tables; MTBO rows follow the forest rows (they carry `sport`)."""
    countries: dict[str, dict] = {}

    def slot(entry: tuple[str, str, str]) -> dict:
        return countries.setdefault(entry[0], {"de": entry[1], "en": entry[2], "sprint": [], "forest": []})

    for kind in ("sprint", "forest"):
        for e in data[kind]:
            e["kind"] = kind
            slot(GERMANY)[kind].append(e)
    for e in data["mtbo"]:
        e["kind"] = "forest"
        slot(GERMANY)["forest"].append(e)
    for e in data["international"]:
        slot(country_of(e["dir"], e["de"]["state"], e["en"]["state"]))[e["kind"]].append(e)
    order = {lang: sorted(countries, key=lambda c: sort_key(countries[c][lang])) for lang in ("de", "en")}
    return {"countries": countries, "order": order, "states": german_states(countries["germany"])}


def german_states(germany: dict) -> dict:
    """The German examples grouped by state: `groups` by id (the plain ASCII form of the German name) and the ids in the
    alphabetical order of each language. Within a state the sprint maps come first."""
    groups: dict[str, dict] = {}
    for kind in ("sprint", "forest"):
        for e in germany[kind]:
            sid = sort_key(e["de"]["state"]).replace(" ", "-")
            group = groups.setdefault(sid, {"de": e["de"]["state"], "en": e["en"]["state"], "entries": []})
            group["entries"].append(e)
    order = {lang: sorted(groups, key=lambda g: sort_key(groups[g][lang])) for lang in ("de", "en")}
    return {"groups": groups, "order": order}


def tables(readme: Path) -> list[list[dict]]:
    """The rows of the example tables in the order they come; a heading starts the next table."""
    found: list[list[dict]] = []
    current: list[dict] | None = None
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.startswith("| Vorschau | Kartenart") or line.startswith("| Preview | Map kind"):
            current = None  # the MTBO table is read by mtbo()
            continue
        if line.startswith("| Vorschau") or line.startswith("| Preview"):
            current = []
            found.append(current)
            continue
        m = ROW.match(line)
        if m and current is not None:
            current.append(
                {
                    "dir": m["dir"],
                    "state": m["state"].strip(),
                    "title": m["title"].strip(),
                    "desc": m["desc"].strip(),
                    "objects": int(m["objects"]),
                    "candidates": int(m["candidates"]),
                    "symbols": int(m["symbols"]),
                    "pdfs": [{"file": l["file"]} for l in LINK.finditer(m["links"])],
                }
            )
    return [t for t in found if t]


def mtbo(readme: Path) -> list[dict]:
    """The rows of the MTBO table that have a preview image; a row without one (the synthetic preview) is left out."""
    rows: list[dict] = []
    in_table = False
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.startswith(("| Vorschau | Kartenart", "| Preview | Map kind")):
            in_table = True
            continue
        m = MTBO_ROW.match(line) if in_table else None
        if m:
            rows.append(
                {
                    "dir": m["dir"],
                    "title": m["title"].strip(),
                    "desc": m["desc"].strip()[:1].upper() + m["desc"].strip()[1:],
                    "objects": int(m["objects"]),
                    "candidates": int(m["candidates"]),
                    "symbols": int(m["symbols"]),
                    "pdfs": [{"file": l["file"]} for l in LINK.finditer(m["links"])],
                }
            )
    return rows


def international(readme: Path) -> list[dict]:
    """The rows of international.md / international.en.md; the heading `## <country>` above a table names the country."""
    rows: list[dict] = []
    country = ""
    for line in readme.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            country = line[3:].strip()
            continue
        m = INTL_ROW.match(line)
        if m:
            rows.append(
                {
                    "dir": m["dir"],
                    "state": country,
                    "kind": "forest" if m["kind"].startswith(("Wald", "Forest")) else "sprint",
                    "title": m["title"].strip(),
                    "desc": m["desc"].strip(),
                    "objects": int(m["objects"]),
                    "candidates": int(m["candidates"]),
                    "symbols": int(m["symbols"]),
                    "pdfs": [{"file": l["file"]} for l in LINK.finditer(m["links"])],
                }
            )
    return rows


def main() -> None:
    examples, out_json, out_images = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    de, en = tables(examples / "README.md"), tables(examples / "README.en.md")
    if len(de) != 2 or len(en) != 2 or [len(t) for t in de] != [len(t) for t in en]:
        sys.exit(f"unexpected tables: de {[len(t) for t in de]}, en {[len(t) for t in en]}")
    data = {}
    for kind, t_de, t_en in zip(["sprint", "forest"], de, en):
        rows = []
        for a, b in zip(t_de, t_en):
            if a["dir"] != b["dir"]:
                sys.exit(f"tables differ: {a['dir']} and {b['dir']}")
            pdfs = [
                {"file": p["file"], "kind": "training" if p["file"].endswith("-training.pdf") else "check"}
                for p in a["pdfs"]
            ]
            rows.append(
                {
                    "dir": a["dir"],
                    "objects": a["objects"],
                    "candidates": a["candidates"],
                    "symbols": a["symbols"],
                    "pdfs": pdfs,
                    "de": {"state": a["state"], "title": a["title"], "desc": a["desc"]},
                    "en": {"state": b["state"], "title": b["title"], "desc": b["desc"]},
                }
            )
            target = out_images / a["dir"]
            target.mkdir(parents=True, exist_ok=True)
            for name in ("preview.webp", "preview-thumb.webp"):
                shutil.copyfile(examples / a["dir"] / name, target / name)
        data[kind] = rows
    intl = []
    for a, b in zip(international(examples / "international.md"), international(examples / "international.en.md")):
        if a["dir"] != b["dir"]:
            sys.exit(f"international tables differ: {a['dir']} and {b['dir']}")
        intl.append(
            {
                "dir": a["dir"],
                "kind": a["kind"],
                "objects": a["objects"],
                "candidates": a["candidates"],
                "symbols": a["symbols"],
                "pdfs": [
                    {"file": p["file"], "kind": "training" if p["file"].endswith("-training.pdf") else "check"}
                    for p in a["pdfs"]
                ],
                "de": {"state": a["state"], "title": a["title"], "desc": a["desc"]},
                "en": {"state": b["state"], "title": b["title"], "desc": b["desc"]},
            }
        )
        target = out_images / a["dir"]
        target.mkdir(parents=True, exist_ok=True)
        for name in ("preview.webp", "preview-thumb.webp"):
            shutil.copyfile(examples / a["dir"] / name, target / name)
    data["international"] = intl
    data["mtbo"] = []
    for a, b in zip(mtbo(examples / "README.md"), mtbo(examples / "README.en.md")):
        if a["dir"] != b["dir"]:
            sys.exit(f"MTBO tables differ: {a['dir']} and {b['dir']}")
        # The state is the one of the forest map of the same area (`mtbo-<place>` next to `<state>-<place>`).
        twin = next((f for f in data["forest"] if f["dir"].endswith(a["dir"].removeprefix("mtbo-"))), None)
        state = {"de": twin["de"]["state"], "en": twin["en"]["state"]} if twin else {"de": "Deutschland", "en": "Germany"}
        data["mtbo"].append(
            {
                "dir": a["dir"],
                "objects": a["objects"],
                "candidates": a["candidates"],
                "symbols": a["symbols"],
                "pdfs": [
                    {"file": p["file"], "kind": "training" if p["file"].endswith("-training.pdf") else "check"}
                    for p in a["pdfs"]
                ],
                "sport": "mtbo",
                "de": {"state": state["de"], "title": a["title"], "desc": a["desc"]},
                "en": {"state": state["en"], "title": b["title"], "desc": b["desc"]},
            }
        )
        target = out_images / a["dir"]
        target.mkdir(parents=True, exist_ok=True)
        for name in ("preview.webp", "preview-thumb.webp"):
            shutil.copyfile(examples / a["dir"] / name, target / name)
    layers = examples / "berlin-viktoriapark" / "layers"
    if layers.is_dir():
        target = out_images / "berlin-viktoriapark" / "layers"
        target.mkdir(parents=True, exist_ok=True)
        for image in layers.glob("*.webp"):
            shutil.copyfile(image, target / image.name)
    data = by_country(data)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"examples: {len(data['countries'])} countries, {sum(len(c['sprint']) + len(c['forest']) for c in data['countries'].values())} maps")


if __name__ == "__main__":
    main()
