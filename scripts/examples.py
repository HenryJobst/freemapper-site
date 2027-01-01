"""Reads the example tables of freemapper's examples folder (README.md: one section per country; deutschland.md: one per
state and the MTBO maps; the same in English) and writes the gallery data. Usage: examples.py <examples dir> <json out> <image out dir>."""

import json
import re
import shutil
import sys
import unicodedata
from pathlib import Path

import layout

ROW = re.compile(
    r'^\| <a href="(?P<dir>[^/"]+)/preview\.webp">.*?</a><br>(?P<links>.*?) \| (?P<kind>[^|]+?) \| '
    r'\[(?P<title>[^\]]+)\]\([^)]*\): (?P<desc>.*?) \| (?P<objects>\d+) \| (?P<candidates>\d+) \| (?P<symbols>\d+) \|$'
)
MTBO_ROW = re.compile(
    r'^\| <a href="(?P<dir>[^/"]+)/preview\.webp">.*?</a><br>(?P<links>.*?) \| [^|]+? \| '
    r'\[(?P<title>[^\]]+)\]\([^)]*\): (?P<desc>.*?) \| *(?P<objects>\d+) \| *(?P<candidates>\d+) \| *(?P<symbols>\d+) \|$'
)
LINK = re.compile(r'<a href="[^/"]+/(?P<file>[^"]+\.pdf)">(?P<label>[^<]+)</a>')


# Directory prefix of an example outside Germany -> (id, German name, English name). A prefix that is not listed stops the
# script, so a new country is noticed. The names must equal the headings of README.md and README.en.md.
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
    Germany keeps the order of its page (the states alphabetically); MTBO rows follow the forest rows (they carry
    `sport`)."""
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


def entry(m: re.Match) -> dict:
    return {
        "dir": m["dir"],
        "title": m["title"].strip(),
        "desc": m["desc"].strip(),
        "objects": int(m["objects"]),
        "candidates": int(m["candidates"]),
        "symbols": int(m["symbols"]),
        "pdfs": [
            {"file": l["file"], "kind": "training" if l["file"].endswith("-training.pdf") else "check"}
            for l in LINK.finditer(m["links"])
        ],
    }


def rows(page: Path) -> tuple[list[dict], list[dict]]:
    """The map rows of an overview page, each with the heading `## <country or state>` above it, and the MTBO rows
    (the heading that starts with MTBO). An MTBO row without a preview image (the synthetic preview) is left out."""
    maps: list[dict] = []
    mtbo: list[dict] = []
    heading = ""
    for line in page.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            heading = line[3:].strip()
        elif heading.startswith("MTBO"):
            m = MTBO_ROW.match(line)
            if m:
                row = entry(m)
                row["desc"] = row["desc"][:1].upper() + row["desc"][1:]
                mtbo.append(row)
        elif m := ROW.match(line):
            kind = "forest" if m["kind"].startswith(("Wald", "Forest")) else "sprint"
            maps.append(entry(m) | {"state": heading, "kind": kind})
    return maps, mtbo


def paired(de: list[dict], en: list[dict]) -> list[dict]:
    """The German and the English row of each map as one entry; both pages must list the same maps in any order."""
    english = {r["dir"]: r for r in en}
    if len(de) != len(en) or {r["dir"] for r in de} != set(english):
        sys.exit(f"tables differ: {sorted({r['dir'] for r in de} ^ set(english))}")
    found = []
    for a in de:
        b = english[a["dir"]]
        merged = {k: a[k] for k in ("dir", "objects", "candidates", "symbols", "pdfs")}
        if "kind" in a:
            merged["kind"] = a["kind"]
        for lang, r in (("de", a), ("en", b)):
            merged[lang] = {k: r[k] for k in ("state", "title", "desc") if k in r}
        found.append(merged)
    return found


def main() -> None:
    examples, out_json, out_images = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
    readme = layout.pair(examples, "README")
    abroad_de, abroad_en = rows(examples / readme["de"])[0], rows(examples / readme["en"])[0]
    german_de, mtbo_de = rows(examples / "deutschland.md")
    german_en, mtbo_en = rows(layout.first(examples, "germany.md", "germany.en.md"))
    if not abroad_de or not german_de:
        sys.exit("no example tables found")
    german = paired(german_de, german_en)
    data = {kind: [e for e in german if e["kind"] == kind] for kind in ("sprint", "forest")}
    data["international"] = paired(abroad_de, abroad_en)
    data["mtbo"] = paired(mtbo_de, mtbo_en)
    for e in data["mtbo"]:
        # The state is the one of the forest map of the same area (`mtbo-<place>` next to `<state>-<place>`).
        twin = next((f for f in data["forest"] if f["dir"].endswith(e["dir"].removeprefix("mtbo-"))), None)
        e["sport"] = "mtbo"
        e["de"]["state"] = twin["de"]["state"] if twin else "Deutschland"
        e["en"]["state"] = twin["en"]["state"] if twin else "Germany"
    for e in [*german, *data["international"], *data["mtbo"]]:
        target = out_images / e["dir"]
        target.mkdir(parents=True, exist_ok=True)
        for name in ("preview.webp", "preview-thumb.webp"):
            shutil.copyfile(examples / e["dir"] / name, target / name)
    layers = examples / "berlin-viktoriapark" / "layers"
    if layers.is_dir():
        target = out_images / "berlin-viktoriapark" / "layers"
        target.mkdir(parents=True, exist_ok=True)
        for image in layers.glob("*.webp"):
            shutil.copyfile(image, target / image.name)
    for e in [*german, *data["international"], *data["mtbo"]]:
        e["layers"] = layout.pair(examples, "layers")
    data = by_country(data)
    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"examples: {len(data['countries'])} countries, {sum(len(c['sprint']) + len(c['forest']) for c in data['countries'].values())} maps")


if __name__ == "__main__":
    main()
