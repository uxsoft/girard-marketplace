# Czech Building Code

Make agents answer questions about building in the Czech Republic from the law as it stands today,
with exact citations.

**Installs:** the `cz-building-code` skill from this repository, following `main`, into Girard's global
skills, where every agent finds it.

Ask in Czech or English, for example "Do I need a permit for a 45 m² garage?" or "Jaká je minimální
výška obytné místnosti?". The skill:

- fetches laws and decrees from [e-Sbírka](https://e-sbirka.gov.cz), the official Collection of Laws,
  in the version valid on any day, including the building act (283/2021) and the construction
  requirements (146/2024);
- maps topics for family houses, garages, outbuildings and general rules to the exact sections, with a
  dated cheat sheet of common limits;
- looks up ČSN standards in the [ČAS catalogue](https://csnonline.agentura-cas.cz): title, validity,
  edition and amendments, and whether a law makes them binding;
- knows the transition rules of the building act's amendment of 1 January 2027.

## What it doesn't do

It doesn't fetch or quote the text of ČSN standards. ČAS
[doesn't license them for use with AI](https://agenturacas.gov.cz/uzivani-ceskych-technickych-norem-a-umela-inteligence/),
even for paying subscribers. The skill links to where you can read them, including the free
[sponsored access](https://sponzorpristup.agentura-cas.cz) to standards that a law makes binding.

It is no replacement for an authorised designer, the building office or a lawyer.

## Updates

The skill follows this repository's `main` branch. When it changes, Settings → Marketplace →
Skills shows **Update**.

## Notes

Needs Python 3.10 or later (`python3`) on `PATH` and access to `e-sbirka.gov.cz` and
`csnonline.agentura-cas.cz`. No keys or sign-in. e-Sbírka asks automated clients for a contact address;
set `CZ_BUILDING_CONTACT` to an email or URL to send one. Fetched laws are cached for a day in
`~/.cache/cz-building-code`.

Run the tests with `python3 cz-building-code/scripts/test_scripts.py`.
