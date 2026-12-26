#!/usr/bin/env python3
"""Look up Czech technical standards (ČSN) in ČAS's public catalogue.

  csn.py search "73 0802" [--all]     by designation, valid standards only by default
  csn.py search --title "schodiště"   by words in the Czech title, with diacritics
  csn.py show 517952                  one standard, by catalogue number

Shows catalogue data only: designation, title, validity and amendments. It
never opens a standard's text or preview, signs in, exports or saves results:
ČAS doesn't license ČSN for use with AI, nor building datasets from the
catalogue. Run it for the standards a question needs, never in a loop.
Python standard library only.
"""

import argparse
import html
import http.cookiejar
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request

SITE = "https://csnonline.agentura-cas.cz/"
FORM = "ctl00$ContentPlaceHolder1$"
LIMIT = 20


class LookupFailed(Exception):
    """A lookup that can't be answered, with a message for the user."""


def changed() -> str:
    return (f"The ČSN catalogue's pages have changed, so this script needs an update. "
            f"Search at {SITE}podrobne.aspx instead.")


def opener():
    agent = "cz-building-code-skill/1.0"
    if contact := os.environ.get("CZ_BUILDING_CONTACT"):
        agent += f" ({contact})"
    built = urllib.request.build_opener(
        urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    built.addheaders = [("User-Agent", agent)]
    return built


def read(browser, page: str, data: dict | None = None) -> str:
    body = urllib.parse.urlencode(data).encode() if data else None
    try:
        with browser.open(SITE + page, body, timeout=60) as response:
            return response.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        raise LookupFailed(f"The ČSN catalogue answered HTTP {e.code}. Try again later.")
    except OSError as e:
        raise LookupFailed(f"Can't reach the ČSN catalogue: {e}. Say so; don't guess.")


def plain(text: str) -> str:
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text))).strip()


ENTRY = re.compile(
    r"<strong>(?P<name>[^<]*)</strong>\s*"
    r"<a[^>]*javascript:(?P<kind>detail|detailzmeny)\((?P<number>\d+)\)[^>]*>(?P<title>.*?)</a>"
    r"(?P<rest>.*?)(?=<strong>[^<]*</strong>\s*<a[^>]*javascript:detail|\Z)", re.S)


def parse_results(page: str) -> tuple[int, list[dict]]:
    """How many standards matched, and those listed on the page."""
    count = re.search(r"Vyhovuje\s+(\d+)", page)
    if not count and (problem := re.search(r'(?s)class="errortable".*?</table>', page)):
        if "nevyhovuje žádná norma" in plain(problem[0]):
            return 0, []
        raise LookupFailed(f"The ČSN catalogue says: {plain('<' + problem[0])}")
    if not count:
        raise LookupFailed(changed())
    entries = []
    # Only standards with amendments are wrapped in a `vysledky-item`; every
    # standard and amendment has its own row.
    for item in re.split(r'<div class="vysledky-row[^"]*">', page)[1:]:
        status = re.search(r'class="vysledky-status[^"]*"[^>]*>\s*<img[^>]*alt="([^"]*)"', item)
        for match in ENTRY.finditer(item):
            issued = re.search(r"Vydána:\s*<strong>(.*?)</strong>", match["rest"], re.S)
            sign = re.search(r"Třídící znak:\s*<strong>(.*?)</strong>", match["rest"], re.S)
            title = plain(match["title"])
            title = re.sub(r"^(Změna|Oprava) ke stažení: (.*?)\s*\(Katalogové číslo.*$",
                           r"\1 \2", title)
            entries.append({
                "name": plain(match["name"]),
                "title": title,
                "number": match["number"],
                "change": match["kind"] == "detailzmeny",
                "status": html.unescape(status[1]) if status else "?",
                "issued": plain(issued[1]) if issued else "?",
                "sign": plain(sign[1]) if sign else "?",
            })
    pages = re.search(r"Aktuální strana\s+\d+\s+z\s+(\d+)", page)
    listed = sum(not entry["change"] for entry in entries)
    # Rather fail than leave standards out unnoticed.
    if listed < int(count[1]) and (not listed or not pages or int(pages[1]) == 1):
        raise LookupFailed(changed())
    return int(count[1]), entries


def parse_detail(page: str) -> list[tuple[str, str]]:
    rows = []
    for row in re.findall(r"(?s)<tr[^>]*>(.*?)</tr>", page):
        cells = [plain(c) for c in re.findall(r"(?s)<td[^>]*>(.*?)</td>", row)]
        if len(cells) >= 2 and cells[0] and any(cells[1:]):
            rows.append((cells[0], " ".join(c for c in cells[1:] if c)))
    if not any(label == "Katalogové číslo" for label, _ in rows):
        raise LookupFailed(changed())
    return rows


def cmd_search(args) -> None:
    # The catalogue has "ČSN" in every designation; searching for it finds less.
    wanted = re.sub(r"^\s*ČSN\s+(?=\d)", "", args.text or "", flags=re.IGNORECASE).strip()
    if not wanted and not args.title:
        raise LookupFailed("Give a designation like \"73 0802\", or --title.")
    browser = opener()
    form = read(browser, "podrobne.aspx")
    data = {name: html.unescape(value) for name, value in re.findall(
        r'<input type="hidden" name="(__[^"]+)"[^>]*value="([^"]*)"', form)}
    if "__VIEWSTATE" not in data:
        raise LookupFailed(changed())
    data |= {
        FORM + "stav": "platneineplatne" if args.all else "pouzeplatne",
        FORM + "TextBox1": wanted,
        FORM + "ceskynazev": args.title or "",
        FORM + "Button1": "Vyhledat",
    }
    count, entries = parse_results(read(browser, "podrobne.aspx", data))
    print(f"{count} {'match' if args.all else 'valid match'}{'' if count == 1 else 'es'} "
          f"(ČAS catalogue, {SITE})")
    standards = []
    for entry in entries:
        if entry["change"] and standards:
            standards[-1][1].append(entry)
        else:
            standards.append((entry, []))
    for entry, changes in standards[:LIMIT]:
        print(f"{entry['name']} – {entry['title']}\n"
              f"  {entry['status']}, issued {entry['issued'] or '?'}, class {entry['sign']}, "
              f"catalogue no. {entry['number']}")
        if changes:
            print("  amendments: " + ", ".join(
                f"{c['title']} ({c['issued'] or '?'})" for c in changes))
    if count > min(LIMIT, len(standards)):
        print("… more match. Search for something narrower.")
    if not count:
        raise LookupFailed("No match. Check the designation, or add --all for withdrawn ones.")


def cmd_show(args) -> None:
    page = f"DetailNormy.aspx?k={args.number}"
    for label, value in parse_detail(read(opener(), page)):
        print(f"{label}: {value}")
    print(f"Link: {SITE}{page}")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search")
    search.add_argument("text", nargs="?", help='a designation, like "73 0802" or "EN 1990"')
    search.add_argument("--title", help="words in the Czech title")
    search.add_argument("--all", action="store_true", help="include withdrawn standards")
    search.set_defaults(run=cmd_search)
    show = commands.add_parser("show")
    show.add_argument("number", type=int, help="the catalogue number")
    show.set_defaults(run=cmd_show)
    args = parser.parse_args(argv)
    try:
        args.run(args)
    except LookupFailed as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
