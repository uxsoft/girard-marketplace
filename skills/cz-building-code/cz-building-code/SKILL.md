---
name: cz-building-code
description: "Czech building law and standards: look up current laws in e-Sbírka and ČSN standards in the official catalogue, with exact citations. Use for any question about building, renovating or permitting in the Czech Republic, in Czech or English: stavební zákon 283/2021, vyhláška 146/2024, povolení záměru, stavební povolení, drobná stavba, rodinný dům, garáž, pergola, plot, odstupy, výška místnosti, schodiště, požární bezpečnost, PENB, ČSN norms, or checking a project against Czech requirements."
---

# Czech building code

Answer from the law's current text, never from memory: the rules changed in 2024, in July and December
2026 and on 1 January 2027, and what you remember is probably an older version.

Run the scripts from this skill's folder. They need only `python3` and internet access.

```sh
python3 scripts/esbirka.py get 146/2024 "§ 38"                       # a section, valid today
python3 scripts/esbirka.py get 283/2021 "příloha 1" --date 2027-01-01  # valid on a given day
python3 scripts/esbirka.py get 283/2021 "příloha 1 odst. 1 písm. a) bod 1"  # just one point
python3 scripts/esbirka.py search 146/2024 "zábradlí"                # find text within one law
python3 scripts/esbirka.py outline 283/2021                          # its sections
python3 scripts/esbirka.py info 146/2024                             # versions, repeal
python3 scripts/csn.py search "73 0833"                              # a standard and its amendments
python3 scripts/csn.py search --title "schodiště"                    # standards by title
python3 scripts/csn.py show 86662                                    # details by catalogue number
```

## Steps

1. **Get the facts that decide the answer**: what is being built, where (municipality), and the date
   of the application or documentation. Ask only when the answer depends on it; otherwise state your
   assumption.
2. **Find the rule.** `references/topics.md` maps topics to laws and sections. `references/values.md`
   lists common limits, to orient yourself. Read `references/legal-status.md` when a decree is reported
   as repealed, when proceedings started before 1 January 2027, or when the documentation was drawn up
   before then: older wording can apply.
3. **Fetch the section and read all of it**, including the exceptions and any annex it refers to. Use
   `--date` for the day that matters.
4. **Look up each ČSN** you mention with `csn.py`: whether it is valid, its edition and amendments.
5. **Answer** in the user's language, keeping Czech legal terms in brackets. Lead with the practical
   answer, then the reasons.

## What an answer must have

- An exact citation for every requirement, such as "§ 38 odst. 1 vyhlášky č. 146/2024 Sb.", with the
  version's date and the e-Sbírka link. Say once that a version compiled for a date is informative.
- The force of each rule: **law**, **ČSN that a law makes binding**, **ČSN that is presumed enough**, or
  **voluntary ČSN**. `references/topics.md` explains how to tell.
- What you didn't check: the local plan, local regulations in Prague and regional capitals, protected
  areas, network owners' requirements.
- For structural, fire-safety and energy design, and anything borderline, say that an authorised
  designer (autorizovaná osoba) or the building office must confirm it.

## ČSN texts

ČAS doesn't license standards for use with AI (`references/legal-status.md`).

- Say which standard applies, why, its status and where to read it. Never quote or paraphrase its
  content, and never give its values from memory, even when asked: say why, and link to it.
- Don't ask the user to paste a standard's text, and don't open standards or their previews in a
  browser or download them.
- Use `csn.py` for the standards a question needs, one at a time. Don't collect catalogue data.

## When something fails

- A lookup error means you don't know. Say so and link to https://e-sbirka.gov.cz or
  https://csnonline.agentura-cas.cz; don't fill the gap from memory or `values.md` alone.
- "REPEALED" with "TRANSITION" means the decree is still followed. Pass that on.
- Tables from laws come without merged cells, and images are missing. Point to the link if it matters.
