"""Check the static Pages artifact using only the Python standard library."""

import csv
import json
import sys
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.links = set()
        self.alternates = {}
        self.canonical = self.lang = self.redirect = None
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "html":
            self.lang = attrs.get("lang")
        if tag == "link" and attrs.get("rel") == "canonical":
            self.canonical = attrs["href"]
        if tag == "link" and "hreflang" in attrs:
            self.alternates[attrs["hreflang"]] = attrs["href"]
        if tag == "meta" and attrs.get("http-equiv") == "refresh":
            self.redirect = attrs["content"].split("=", 1)[-1]
        for key in ("href", "src", "action", "data-json"):
            if attrs.get(key):
                self.links.add(attrs[key])
        if tag == "option" and "value" in attrs:
            self.links.add(attrs["value"])
        if "srcset" in attrs:
            self.links.update(item.split()[0] for item in attrs["srcset"].split(","))


def check_site(root, base):
    base = base.rstrip("/") + "/"
    prefix = urlsplit(base).path
    locales = {"en": "en-US", "tr": "tr-TR"}
    pages = {}
    for path in root.rglob("*.html"):
        relative = path.relative_to(root).as_posix()
        url = base + relative.removesuffix("index.html")
        page = pages[url] = Page(path)
        for link in page.links:
            target = urlsplit(urljoin(url, link))
            if target.netloc != urlsplit(base).netloc:
                continue
            assert target.path.startswith(prefix), (relative, link)
            file = root / unquote(target.path[len(prefix):])
            if file.is_dir():
                file /= "index.html"
            assert file.is_file(), f"{relative} links to missing {link}"

    assert pages[base].redirect == base + "en/", "Missing English redirect"
    with Path("migration/urls.csv").open(encoding="utf-8") as manifest:
        rows = list(csv.DictReader(manifest))
    assert len({r["new_path"] for r in rows}) == len(rows), "Duplicate destination"
    translations = {}
    for row in rows:
        path = row["new_path"].lstrip("/")
        assert path.startswith(row["lang"] + "/"), path
        if not path.endswith("/"):
            assert (root / path).is_file(), path
            continue
        page = pages[base + path]
        assert page.canonical == base + path, path
        assert page.lang == locales[row["lang"]], path
        group = translations.setdefault(row["translation_key"], {})
        assert page.lang not in group, f"Duplicate translation for {path}"
        group[page.lang] = base + path

    for group in translations.values():
        for url in group.values():
            if len(group) > 1:
                assert pages[url].alternates == group, url
                assert all(urlsplit(other).path in pages[url].links for other in group.values()), url

    maps = {e.text for e in ET.parse(root / "sitemap.xml").findall(".//{*}loc")}
    for lang in locales:
        folder = root / lang
        assert base + lang + "/sitemap.xml" in maps
        urls = {e.text for e in ET.parse(folder / "sitemap.xml").findall(".//{*}loc")}
        search = json.loads((folder / "search/index.json").read_text(encoding="utf-8"))
        posts = {urljoin(base, item["permalink"]) for item in search}
        feed = ET.parse(folder / "index.xml").findall("./channel/item/link")
        assert posts == {e.text for e in feed}, f"{lang} RSS and search disagree"
        assert posts <= urls and all(u.startswith(base + lang + "/posts/") for u in posts), lang
        archive = pages[base + lang + "/archives/"]
        assert all(urlsplit(u).path in archive.links for u in posts), lang
        for row in rows:
            if row["lang"] == lang and row["source_file"].startswith("_posts/"):
                assert base + row["new_path"][1:] in posts, row["new_path"]
        print(f"{lang}: {len(posts)} posts in search, archive, RSS and sitemap")
    print(f"Checked {len(pages)} HTML files at {base}")


if __name__ == "__main__":
    check_site(Path(sys.argv[1]), sys.argv[2])
