#!/usr/bin/env python3
"""Offline tests for esbirka.py and csn.py: python3 test_scripts.py"""

import contextlib
import datetime as dt
import io
import unittest
from unittest import mock

import csn
import esbirka


def fragment(path, text, kind="Odstavec_Dc", depth=5, cite=""):
    return {"eli": f"/eli/cz/sb/2024/146/2026-07-01/dokument/{path}", "xhtml": text,
            "kodTypuFragmentu": kind, "hloubka": depth, "zkracenaCitace": cite}


VERSION = {
    "staleUrl": "/sb/2024/146/2026-07-01", "uplnaCitace": "Vyhláška č. 146/2024 Sb.",
    "datumUcinnostiZneniOd": "2026-07-01", "datumUcinnostiZneniDo": "2026-12-31",
    "datumUcinnostiOd": "2024-07-01", "datumZruseni": "2027-01-01",
    "rusiciDokumentSbirky": {"kodDokumentuSbirky": "215/2026 Sb."},
}
PAGES = [
    [fragment("norma/cast_4/par_38", "<var>§ 38</var>", "Paragraf", 4, "§ 38 vyhlášky č. 146/2024 Sb."),
     fragment("norma/cast_4/par_38/frag_1", "Výšky", "Nadpis_pod"),
     fragment("norma/cast_4/par_38/odst_1", "<var>(1)</var> Minimálně 2,5&nbsp;m.", cite="§ 38 odst. 1 vyhlášky č. 146/2024 Sb.")],
    [fragment("norma/cast_4/par_38/odst_10", "Jiný odstavec."),
     fragment("norma/cast_4/par_39", "§ 39", "Paragraf", 4),
     fragment("prilohy/priloha_1/frag_2", "<table><tr><th>účel</th><th>m<sup>2</sup></th></tr>"
              "<tr><td>bydlení</td><td>120</td></tr></table>", "Tabulka")],
]


def fake_fetch(path):
    """e-Sbírka with one law, 146/2024, repealed on 1 January 2027."""
    prefix = esbirka.quote("/sb/2024/146")
    if "/fragmenty?cisloStranky=" in path:
        page = int(path.rsplit("=", 1)[1])
        return {"pocetStranek": len(PAGES), "seznam": PAGES[page]}
    if not path.startswith(prefix):
        return None
    day = path[len(prefix) + 3:]
    return VERSION if not day or "2024-07-01" <= day < "2027-01-01" else None


@mock.patch.object(esbirka, "fetch", fake_fetch)
class Laws(unittest.TestCase):
    def run_script(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = esbirka.main(list(args))
        return code, out.getvalue(), err.getvalue()

    def test_reads_every_page(self):
        self.assertEqual(len(esbirka.fragments(VERSION)), 6)

    def test_get_shows_the_section_with_citations(self):
        code, out, _ = self.run_script("get", "146/2024", "§ 38 odst. 1", "--date", "2026-12-31")
        self.assertEqual(code, 0)
        self.assertIn("[§ 38 odst. 1] (1) Minimálně 2,5 m.", out)
        self.assertNotIn("Jiný odstavec", out)
        self.assertIn("https://e-sbirka.gov.cz/sb/2024/146/2026-07-01", out)

    def test_tables_keep_their_cells(self):
        _, out, _ = self.run_script("get", "146/2024", "příloha č. 1", "--date", "2026-12-31")
        self.assertIn("účel | m^2", out)
        self.assertIn("bydlení | 120", out)

    def test_missing_section_fails(self):
        code, _, err = self.run_script("get", "146/2024", "§ 999", "--date", "2026-12-31")
        self.assertEqual(code, 1)
        self.assertIn("§ 999", err)

    def test_repealed_decree_falls_back_with_a_transition_warning(self):
        code, out, _ = self.run_script("get", "146/2024", "§ 38", "--date", "2027-01-02")
        self.assertEqual(code, 0)
        self.assertIn("REPEALED from 2027-01-01 by 215/2026 Sb.", out)
        self.assertIn("TRANSITION", out)
        self.assertIn("2,5 m", out)

    def test_transition_ends(self):
        _, warnings = esbirka.resolve("146/2024", dt.date(2028, 1, 1))
        self.assertIn("no longer followed", warnings[-1])

    def test_law_before_it_was_in_force(self):
        code, _, err = self.run_script("info", "146/2024", "--date", "2020-01-01")
        self.assertEqual(code, 1)
        self.assertIn("no version", err)

    def test_unknown_law(self):
        code, _, err = self.run_script("info", "9999/2099")
        self.assertEqual(code, 1)
        self.assertIn("has no 9999/2099", err)

    def test_search_ignores_diacritics(self):
        code, out, _ = self.run_script("search", "146/2024", "minimalne", "--date", "2026-12-31")
        self.assertEqual(code, 0)
        self.assertIn("[§ 38 odst. 1]", out)

    def test_changed_format_is_an_error(self):
        with mock.patch.object(esbirka, "fetch", lambda path: {"unexpected": 1}):
            code, _, err = self.run_script("info", "146/2024")
        self.assertEqual(code, 1)
        self.assertIn("format has changed", err)


class Places(unittest.TestCase):
    def test_parses_places(self):
        for place, parts in {
            "§ 171": ["par_171"],
            "§ 212a odst. 1 písm. a)": ["par_212a", "odst_1", "pism_a"],
            "příloha č. 1 odst. 1 písm. a) bod 35": ["priloha_1", "odst_1", "pism_a", "bod_35"],
            "příloha 8 část 10": ["priloha_8", "cast_10"],
            "čl. II bod 53": ["cl_2", "bod_53"],
            "čl. LXXXIV": ["cl_84"],
        }.items():
            self.assertEqual(esbirka.parse_place(place), parts, place)

    def test_rejects_what_it_cannot_read(self):
        for place in ("schodiště", "§ 38 a okolí"):
            with self.assertRaises(esbirka.LookupFailed):
                esbirka.parse_place(place)


def row(name, number, title, kind="detail", issued="7.2024"):
    return (f'<div class="vysledky-row"><div class="vysledky-status platna"><img src="x" alt="Platná">'
            f'</div><strong>{name}</strong><a href="#" onclick="javascript:{kind}({number});return '
            f'false;">{title}</a>Kat. č.: <strong>{number}</strong> | Třídící znak: <strong>734001'
            f'</strong> | Vydána: <strong>{issued}</strong></div>'
            f'<a onclick="javascript:detail({number});return false;">Detail normy</a></div>')


def results(count, *rows, pages=1):
    return f"Aktuální strana 1 z {pages}</span>Vyhovuje {count} produktů" + "".join(rows)


class Catalogue(unittest.TestCase):
    # Only standards with amendments are wrapped in a `vysledky-item`.
    WRAPPED = ('<div class="vysledky-item">' + row("ČSN 73 0802 ed. 2", 517952, "Nevýrobní objekty")
               + row("ČSN 73 0802 ed. 2", 521896, "Změna ke stažení: Z1 (Katalogové číslo: 521896)",
                     "detailzmeny") + "</div>")
    BARE = row("ČSN 73 4001", 519660, "Přístupnost")

    def test_lists_standards_with_and_without_amendments(self):
        count, entries = csn.parse_results(results(2, self.WRAPPED, self.BARE))
        self.assertEqual(count, 2)
        self.assertEqual([(e["number"], e["title"], e["change"]) for e in entries], [
            ("517952", "Nevýrobní objekty", False),
            ("521896", "Změna Z1", True),
            ("519660", "Přístupnost", False)])
        self.assertEqual((entries[2]["status"], entries[2]["issued"]), ("Platná", "7.2024"))

    def test_fails_when_a_standard_is_missing(self):
        with self.assertRaises(csn.LookupFailed):
            csn.parse_results(results(2, self.BARE))
        self.assertEqual(csn.parse_results(results(40, self.BARE, pages=2))[0], 40)

    def test_no_match(self):
        page = ('<table class="errortable"><tr><td>Zadaným podmínkám nevyhovuje žádná norma.'
                "</td></tr></table>")
        self.assertEqual(csn.parse_results(page), (0, []))

    def test_changed_pages_are_an_error(self):
        for parse in (csn.parse_results, csn.parse_detail):
            with self.assertRaises(csn.LookupFailed):
                parse("<html>Something else</html>")

    def test_detail(self):
        page = ("<tr><td>Katalogové číslo</td><td><span>517952</span></td></tr>"
                "<tr><td>Datum ukončení platnosti</td><td><span></span></td></tr>")
        self.assertEqual(csn.parse_detail(page), [("Katalogové číslo", "517952")])


if __name__ == "__main__":
    unittest.main()
