# State of the law

Checked on 26 December 2026. Confirm with `python3 scripts/esbirka.py info <law>`.

## The change on 1 January 2027

Act 215/2026 Sb. amends the building act and many others. Most of it takes effect on 1 January 2027.
Some points took effect on 1 December 2026, including the new lists of minor and simple structures in
annexes 1 and 2, and a few follow on 1 January 2028 (art. LXXXV).

It repeals these decrees on 1 January 2027 (art. LXXXIV), **but they stay in use for a while**:

| Decree | Subject | Until |
|---|---|---|
| 146/2024 | construction requirements | the new government regulation, at the latest 31 Dec 2027 |
| 131/2024 | documentation | same |
| 149/2024, 157/2024, 190/2024, 227/2024 | forms, planning, information systems, transport projects | same |
| 583/2020, 114/2023 | transport documentation, safe installation of small renewables | same |
| 130/2024 | which municipal offices are building offices | the regional development offices are set up |

The source is art. II: `esbirka.py get 215/2026 "čl. II bod 53" --date 2027-01-01`, also points 54 and 55.
e-Sbírka just shows these decrees as repealed; `esbirka.py` adds the transition note. So from 2027, cite
them as "decree 146/2024 Sb., followed under art. II point 53 of act 215/2026 Sb.", and first check
whether the new regulation under § 333 is out. The scripts can't search for a law by title: search the
web for "nařízení vlády o požadavcích na výstavbu", then confirm its number with `esbirka.py info`. If
you can't tell, say so.

The decrees still point to the building act's old numbering. For example, 146/2024 § 10 odst. 2 cites
příloha 2 odst. 1 písm. q) for the small second dwelling, which is now písm. n).

Which rules a project follows, from art. II of act 215/2026 Sb.:

- **Point 31, construction requirements:** the new ones apply from 1 January 2027. In permit
  proceedings already running by then, meeting the old ones is enough if that is better for the builder.
- **Point 32, procedure:** proceedings already running are finished under the new wording, unless
  another point says otherwise.
- **Point 42, older documentation:** documentation drawn up under the old rules can be submitted for 3
  years, until the end of 2029. The building office reviews it under the old rules, but meeting the new
  construction requirements is enough for the permit.

## The change on 1 July 2026

Decree 97/2026 Sb. amended decree 146/2024. If the documentation for the building permit was drawn up
before 1 July 2026, the decree's earlier wording applies (97/2026 art. II). Fetch it with
`--date 2026-06-30`. The values in `values.md` are from the later wording.

## Versions

- Use the version that applies to the case. The building office judges compliance as of the day of the
  application, unless the builder asks for the day of the decision (283/2021 § 193 odst. 6).
- Old laws still quoted online but repealed: 183/2006 (old building act), 268/2009 (technical
  requirements), 501/2006 (land use) and 398/2009 (accessibility). Rules people remember from them,
  such as 7 m between family houses (501/2006 § 25), need checking against current law.
- Even recent advice can be out of date: an outbuilding by a house without a permit was limited to
  40 m² until 30 November 2026 and to 60 m² since (283/2021 příloha 1).

## Local rules

- **The local plan** (územní plán, regulační plán) decides what may be built where. Ask for the
  municipality and point to its website or the national geoportal; don't guess what a plan says.
- **Prague, and the towns that are seats of regions,** can have their own construction requirements
  (283/2021 § 152 odst. 2, § 333 odst. 3). Prague has regulation 12/2024 Sb. hl. m. Prahy, and Brno
  and Ostrava have their own. They aren't in e-Sbírka: find the version in force at
  https://sbirkapp.gov.cz.

## ČSN and AI

ČAS, the Czech standards agency, says that no licence, not even a paid ČSN online subscription, covers
using standards with AI: https://agenturacas.gov.cz/uzivani-ceskych-technickych-norem-a-umela-inteligence/
(19 November 2026). That includes entering their content into external systems, extracting text or data,
and collecting metadata into datasets or local indexes. So this skill only looks up single catalogue
entries.

Where people can read a standard:

- **Sponsored access**, free: standards that a law makes binding, for reading online after
  registration, without copying, downloading or printing. https://sponzorpristup.agentura-cas.cz
- **ČSN online**, paid: https://csnonline.agentura-cas.cz
- **ČAS e-shop**, single standards: https://eshop.agentura-cas.cz
