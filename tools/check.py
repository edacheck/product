"""Dependency-free checks for the publishable static site."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

PUBLIC = Path(__file__).resolve().parents[1] / "public"


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.identifiers = set()
        self.references = []
        self.errors = []
        self.headings = 0
        self.images = []

    def handle_starttag(self, tag, attributes):
        values = dict(attributes)
        identifier = values.get("id")
        if identifier:
            if identifier in self.identifiers:
                self.errors.append(f"Duplicate id: {identifier}")
            self.identifiers.add(identifier)
        if tag == "h1":
            self.headings += 1
        if tag == "img":
            self.images.append(values)
            if "alt" not in values:
                self.errors.append("Image without alt text")
        if tag == "script":
            self.errors.append("Unexpected script in static website")
        for attribute in ("href", "src"):
            if attribute in values:
                self.references.append(values[attribute])


def validate(markup, public=PUBLIC):
    page = Page()
    page.feed(markup)
    errors = page.errors.copy()
    if page.headings != 1:
        errors.append("Expected exactly one h1")
    for reference in page.references:
        address = urlsplit(reference)
        if address.scheme in {"https", "mailto"}:
            continue
        if address.scheme or address.netloc:
            errors.append(f"Unexpected URL: {reference}")
            continue
        if address.fragment and address.fragment not in page.identifiers:
            errors.append(f"Missing anchor: {reference}")
        if address.path:
            destination = (public / unquote(address.path)).resolve()
            if not destination.is_relative_to(public.resolve()) or not destination.exists():
                errors.append(f"Missing or unsafe local file: {reference}")
    return errors


def check():
    errors = validate((PUBLIC / "index.html").read_text(encoding="utf-8"))
    if (PUBLIC / "CNAME").read_text(encoding="ascii") != "edacheck.ru\n":
        errors.append("Unexpected custom domain")
    if not (PUBLIC / ".nojekyll").is_file():
        errors.append("Missing GitHub Pages marker")
    for asset in ("fasie.png", "omelet.png", "yogurt.png"):
        filename = PUBLIC / "assets" / asset
        if not filename.is_file() or not filename.read_bytes().startswith(b"\x89PNG\r\n\x1a\n"):
            errors.append(f"Missing or invalid PNG: {asset}")
    return errors


if __name__ == "__main__":
    failures = check()
    if failures:
        raise SystemExit("\n".join(failures))
    print("Static site checks passed: local assets, anchors, metadata and Pages files.")
