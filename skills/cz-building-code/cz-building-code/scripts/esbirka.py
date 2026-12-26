#!/usr/bin/env python3
"""Look up Czech laws in e-Sbírka, the official Collection of Laws.

  esbirka.py info 146/2024 [--date 2027-01-02]
  esbirka.py outline 146/2024
  esbirka.py get 283/2021 "§ 171" ["příloha 1" ...] [--date 2027-01-01]
  esbirka.py search 146/2024 "schodiště"

Python standard library only. Follows https://e-sbirka.gov.cz/llms.txt: one law
at a time, sequential requests a second apart, no PDF/DOCX generation. Set
CZ_BUILDING_CONTACT to add a contact address to the User-Agent.
"""

import argparse
import datetime as dt
import hashlib
import html
import json
import os
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

SITE = "https://e-sbirka.gov.cz"
API = SITE + "/sbr-cache/dokumenty-sbirky/"
DELAY = 1.0
CACHE_SECONDS = 24 * 3600

# Implementing decrees repealed on 1 Jan 2027 by art. LXXXIV of 215/2026 Sb.
# that art. II points 53 to 55 keep in use for a while.
REPEALED_BY_215 = {"583/2020", "114/2023", "130/2024", "131/2024", "146/2024",
                   "149/2024", "157/2024", "190/2024", "227/2024"}
REPEAL_DAY = dt.date(2027, 1, 1)
LAST_DAY = dt.date(2027, 12, 31)


class LookupFailed(Exception):
    """A lookup that can't be answered, with a message for the user."""


_last_request = 0.0


def cache_dir() -> Path:
    base = os.environ.get("XDG_CACHE_HOME") or Path.home() / ".cache"
    return Path(base) / "cz-building-code"


def fetch(path: str):
    """The JSON at `path`, or None when e-Sbírka doesn't have the document."""
    global _last_request
    cached = cache_dir() / (hashlib.sha256(path.encode()).hexdigest() + ".json")
    try:
        if time.time() - cached.stat().st_mtime < CACHE_SECONDS:
            return json.loads(cached.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        pass
    time.sleep(max(0.0, _last_request + DELAY - time.monotonic()))
    agent = "cz-building-code-skill/1.0"
    if contact := os.environ.get("CZ_BUILDING_CONTACT"):
        agent += f" ({contact})"
    request = urllib.request.Request(
        API + path, headers={"User-Agent": agent, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=60) as response:
            body = response.read().decode("utf-8")
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise LookupFailed(f"e-Sbírka answered HTTP {e.code}. Try again later or open {SITE}.")
    except OSError as e:
        raise LookupFailed(f"Can't reach e-Sbírka: {e}. Don't answer from memory; open {SITE}.")
    finally:
        _last_request = time.monotonic()
    try:
        data = json.loads(body)
    except ValueError:
        raise LookupFailed(changed())
    try:
        cached.parent.mkdir(parents=True, exist_ok=True)
        cached.write_text(body, encoding="utf-8")
    except OSError:
        pass  # Only a cache.
    return data


def changed() -> str:
    return (f"e-Sbírka's data format has changed, so this script needs an update. "
            f"Read the law at {SITE} instead.")


def quote(url: str) -> str:
    return urllib.parse.quote(url, safe="")


def parse_law(text: str) -> tuple[int, int]:
    match = re.fullmatch(r"\s*(\d{1,4})\s*/\s*(\d{4})(\s*Sb\.?)?\s*", text)
    if not match:
        raise LookupFailed(f"{text!r} isn't a law number. Write it like 283/2021.")
    return int(match[1]), int(match[2])


def resolve(law: str, date: dt.date | None) -> tuple[dict, list[str]]:
    """The version of `law` valid on `date` (today by default), with warnings."""
    number, year = parse_law(law)
    law = f"{number}/{year}"
    base = f"/sb/{year}/{number}"
    day = date or dt.date.today()
    warnings = []
    info = fetch(quote(f"{base}/{day}"))
    if info is None:
        latest = fetch(quote(base))
        if latest is None:
            raise LookupFailed(f"e-Sbírka has no {law} Sb.")
        repealed = latest.get("datumZruseni")
        if not repealed or day < dt.date.fromisoformat(repealed):
            start = latest.get("datumUcinnostiOd") or "an unknown date"
            raise LookupFailed(f"{law} Sb. has no version for {day} (in force from {start}).")
        last = dt.date.fromisoformat(repealed) - dt.timedelta(days=1)
        info = fetch(quote(f"{base}/{last}")) or latest
        by = (info.get("rusiciDokumentSbirky") or {}).get("kodDokumentuSbirky", "another law")
        warnings.append(f"REPEALED from {repealed} by {by.rstrip(chr(46))}. "
                        "Showing the last version that was in force.")
    if "staleUrl" not in info or "uplnaCitace" not in info:
        raise LookupFailed(changed())
    if law in REPEALED_BY_215:
        warnings.append(transition_note(law, day))
    return info, warnings


def transition_note(law: str, day: dt.date) -> str:
    if day < REPEAL_DAY:
        return ("215/2026 Sb. repeals this decree on 2027-01-01, but it stays in use for a "
                "transition period. See references/legal-status.md.")
    if law == "130/2024":
        return ("TRANSITION: still followed until the regional development offices (úřady "
                "rozvoje území krajů) are set up (215/2026 Sb., art. II point 55).")
    if day <= LAST_DAY:
        return ("TRANSITION: still followed until the new government regulation under § 333 of "
                "283/2021 Sb. takes effect, at the latest until 2027-12-31 (215/2026 Sb., "
                "art. II points 53 and 54). Check whether the new regulation is out already.")
    return ("The transition period of 215/2026 Sb. ended on 2027-12-31: this decree is no longer "
            "followed. Find the regulation that replaced it.")


def fragments(info: dict) -> list[dict]:
    result, page = [], 0
    while True:
        data = fetch(f"{quote(info['staleUrl'])}/fragmenty?cisloStranky={page}")
        if not isinstance(data, dict) or not isinstance(data.get("seznam"), list):
            raise LookupFailed(changed())
        result += data["seznam"]
        page += 1
        if page >= int(data.get("pocetStranek", 1)):
            break
    if not result:
        raise LookupFailed(changed())
    return result


def text_of(fragment: dict) -> str:
    text = fragment.get("xhtml") or ""
    if "<table" in text:
        rows = []
        for row in re.findall(r"(?s)<tr.*?</tr>", text):
            cells = re.findall(r"(?s)<t[dh][^>]*>(.*?)</t[dh]>", row)
            rows.append(" | ".join(plain(c) for c in cells))
        note = "[Table: merged cells are not repeated; check the layout at the link.]"
        return "\n".join([note, *rows])
    if "<img" in text:
        text += " [An image or formula is missing here: see the link.]"
    return plain(text)


def plain(text: str) -> str:
    text = re.sub(r"<sup>(.*?)</sup>", r"^\1", text)
    text = re.sub(r"<sub>(.*?)</sub>", r"_\1", text)
    text = re.sub(r"<(br|/p|/mo|/mi|/mn)\b[^>]*>", " ", text)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    return re.sub(r"\s+", " ", text).strip()


def path_of(fragment: dict) -> list[str]:
    """The fragment's place in the law, like ['norma', 'par_171', 'odst_1']."""
    return fragment.get("eli", "").partition("/dokument")[2].strip("/").split("/")


UNITS = [
    (r"§\s*(\d+[a-z]*)", "par"),
    (r"čl(?:ánek|\.)?\s*([IVXLCDM]+|\d+)\b", "cl"),
    (r"příloh[ay]\s*(?:č\.?)?\s*(\d+)", "priloha"),
    (r"část\s*(\d+)", "cast"),
    (r"odst(?:avec|\.)?\s*(\d+[a-z]?)", "odst"),
    (r"písm(?:eno|\.)?\s*([a-z]+)\)?", "pism"),
    (r"bod\s*(\d+[a-z]*(?:\.\d+)*)", "bod"),
]


def arabic(numeral: str) -> str:
    """An article number the way e-Sbírka's addresses write it: II is 2."""
    if numeral.isdigit():
        return numeral
    values = [dict(I=1, V=5, X=10, L=50, C=100, D=500, M=1000)[c] for c in numeral.upper()]
    return str(sum(-v if v < max(values[i:]) else v for i, v in enumerate(values)))


def parse_place(place: str) -> list[str]:
    """'§ 171 odst. 1 písm. a)' as path parts: par_171, odst_1, pism_a."""
    found, rest = [], place
    for pattern, unit in UNITS:
        if match := re.search(pattern, rest, re.IGNORECASE):
            value = arabic(match[1]) if unit == "cl" else match[1].lower()
            found.append((match.start(), f"{unit}_{value}"))
            rest = rest[:match.start()] + " " * len(match[0]) + rest[match.end():]
    if not found or re.sub(r"[\s,.()]", "", rest):
        raise LookupFailed(f"Can't read {place!r}. Write it like \"§ 171 odst. 1 písm. a)\" "
                           "or \"příloha 1\".")
    return [part for _, part in sorted(found)]


def is_under(path: list[str], place: list[str]) -> bool:
    """Whether `place`'s parts all occur in `path`, in order."""
    parts = iter(path)
    return all(any(p == want for p in parts) for want in place)


def fold(text: str) -> str:
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def short_cite(fragment: dict) -> str:
    cite = fragment.get("zkracenaCitace", "")
    return re.sub(r"\s+(zákona|vyhlášky|nařízení vlády|ústavního zákona) č\. .*$", "", cite)


def show(fragment: dict, base: int) -> None:
    text = text_of(fragment)
    if not text:
        return
    indent = "  " * max(0, fragment.get("hloubka", base) - base)
    if fragment.get("kodTypuFragmentu", "").startswith(("Odstavec", "Pismeno", "Bod")):
        text = f"[{short_cite(fragment)}] {text}"
    print("\n".join(indent + line for line in text.splitlines()))


def header(info: dict, warnings: list[str]) -> None:
    until = info.get("datumUcinnostiZneniDo") or "further notice"
    print(info["uplnaCitace"])
    print(f"Version in force {info.get('datumUcinnostiZneniOd')} to {until}")
    print(f"Source: e-Sbírka, Ministerstvo vnitra ČR, {SITE}{info['staleUrl']} "
          "(a version compiled for a date is informative, not legally binding)")
    for warning in warnings:
        print(f"! {warning}")
    print()


def cmd_info(args) -> None:
    info, warnings = resolve(args.law, args.date)
    header(info, warnings)
    print(f"In force from: {info.get('datumUcinnostiOd')}")
    print(f"Repealed from: {info.get('datumZruseni') or 'not repealed'}")
    changes = [n.get("kodDokumentuSbirky", "") for n in info.get("novely") or []]
    print(f"This version's amendments: {', '.join(changes) or 'none listed'}")


def cmd_outline(args) -> None:
    info, warnings = resolve(args.law, args.date)
    header(info, warnings)
    pending = None
    for fragment in fragments(info):
        kind, text = fragment.get("kodTypuFragmentu", ""), text_of(fragment)
        indent = "  " * max(0, fragment.get("hloubka", 2) - 2)
        if kind in ("Cast", "Hlava", "Dil", "Oddil", "Pododdil", "Paragraf", "Clanek",
                    "Hlavicka_priloha"):
            if pending:
                print(pending)
            pending = indent + text
        elif kind.startswith("Nadpis") and text:
            print(f"{pending}  {text}" if pending else indent + text)
            pending = None
    if pending:
        print(pending)


def cmd_get(args) -> None:
    places = [(place, parse_place(place)) for place in args.place]
    info, warnings = resolve(args.law, args.date)
    everything = fragments(info)
    header(info, warnings)
    missing = []
    for place, parts in places:
        found = [f for f in everything if is_under(path_of(f), parts)]
        if not found:
            missing.append(place)
            continue
        base = min(f.get("hloubka", 0) for f in found)
        for fragment in found:
            show(fragment, base)
        print()
    if missing:
        raise LookupFailed(f"Not in this version: {', '.join(missing)}. "
                           "Use `outline` or `search` to find the right place.")


def cmd_search(args) -> None:
    info, warnings = resolve(args.law, args.date)
    everything = fragments(info)
    header(info, warnings)
    wanted = fold(args.text)
    hits = [f for f in everything if wanted in fold(text_of(f))]
    for fragment in hits[:args.limit]:
        text = text_of(fragment)
        at = max(0, fold(text).find(wanted) - 120)
        print(f"[{short_cite(fragment)}] {'…' if at else ''}{text[at:at + 320]}")
    if len(hits) > args.limit:
        print(f"… and {len(hits) - args.limit} more. Search for something narrower.")
    if not hits:
        raise LookupFailed(f"Nothing matches {args.text!r}. Try a word stem, like 'schodi'.")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    for name, run in (("info", cmd_info), ("outline", cmd_outline),
                      ("get", cmd_get), ("search", cmd_search)):
        command = commands.add_parser(name)
        command.set_defaults(run=run)
        command.add_argument("law", help="like 283/2021")
        if name == "get":
            command.add_argument("place", nargs="+", help='like "§ 171 odst. 1"')
        if name == "search":
            command.add_argument("text")
            command.add_argument("--limit", type=int, default=30)
        command.add_argument("--date", type=dt.date.fromisoformat,
                             help="the version valid on this day (YYYY-MM-DD); today by default")
    args = parser.parse_args(argv)
    try:
        args.run(args)
    except LookupFailed as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
