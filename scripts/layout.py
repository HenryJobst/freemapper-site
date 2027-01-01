"""Which file of a repository is German and which English. Old layout: X.md German, X.en.md English. New layout
(a checkout with README.de.md or CHANGELOG.de.md): X.md English, X.de.md German. Release tags keep the old one."""

from pathlib import Path


def pair(root: Path, stem: str) -> dict[str, str]:
    """The German and the English file name of `stem` in the checkout `root`."""
    if (root / "README.de.md").exists() or (root / "CHANGELOG.de.md").exists():
        return {"de": f"{stem}.de.md", "en": f"{stem}.md"}
    return {"de": f"{stem}.md", "en": f"{stem}.en.md"}


def first(root: Path, *names: str) -> Path:
    """The first of `names` that exists in `root`, else the last one, so that reading it names the file."""
    return next((root / n for n in names if (root / n).exists()), root / names[-1])
