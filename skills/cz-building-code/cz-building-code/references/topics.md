# Where each topic is regulated

Family houses, garages, outbuildings and the rules common to all buildings. Fetch a place with
`python3 scripts/esbirka.py get <law> "<place>"`. For anything else, use `outline` and `search`.

Laws: **283/2021** building act · **146/2024** construction requirements · **131/2024** documentation ·
**23/2008** fire safety · **264/2020** energy performance · **406/2000** energy management ·
**272/2011** noise. Whether the decrees still apply is in `legal-status.md`.

## Does it need a permit?

| Topic | Place |
|---|---|
| Permit duty and exceptions | 283/2021 § 171 |
| Minor structures: no permit (drobné stavby) | 283/2021 příloha 1. Check odst. 2 too: it lists what never counts |
| Simple structures: permit, lighter rules (jednoduché stavby) | 283/2021 příloha 2 |
| Reserved structures (vyhrazené stavby) | 283/2021 příloha 3 |
| Repairs, insulation, alterations | 283/2021 § 6, příloha 1 odst. 1 písm. d) to f) |
| Paving, terrain work, change of land use | 283/2021 příloha 1 odst. 1 písm. j) |
| Terms: building, house, flat, habitable room, floor and built-up area | 283/2021 § 5, § 12, § 13 |

A minor structure still has to follow the local plan and, reasonably applied, the construction
requirements (283/2021 § 137 odst. 6). Other laws can still demand a consent, for example in protected
areas, near roads, railways and power lines, or by water.

## Permit procedure

| Topic | Place |
|---|---|
| Who may draw the documentation | 283/2021 § 156 |
| Which documentation is needed, and its content | 283/2021 § 157, § 158; 131/2024 příloha 1 (permit), příloha 9 (construction of a house) |
| Application, landowner's consent | 283/2021 § 184, § 187 |
| Who is a party; neighbours' objections | 283/2021 § 182, § 190 |
| What the building office assesses | 283/2021 § 193, § 194 |
| Deadlines; fast-track; permit by lapse of time (from 1 Jan 2027) | 283/2021 § 196, § 212, § 212a |
| Validity and extension | 283/2021 § 198 |
| Exemption from construction requirements | 283/2021 § 138, § 228; 146/2024 § 95 lists what can be exempted |
| Builder's duties, site supervision, building log | 283/2021 § 160, § 164, § 165, § 166 |
| Final approval (kolaudace) and use | 283/2021 § 230, § 232 |
| Change of use | 283/2021 § 239 |
| Built without a permit | 283/2021 § 255, § 256 |

## Siting

| Topic | Place |
|---|---|
| Building plot | 283/2021 § 140; 146/2024 § 10 |
| Setbacks and walls on the boundary | 283/2021 § 144; 146/2024 § 11 |
| Fire separation distance: separate from the setback, often larger | 23/2008 § 11 |
| Shading of neighbours | 146/2024 § 20 odst. 4, příloha 4 |
| Parking | 146/2024 § 7, příloha 1 |
| Rainwater | 283/2021 § 140 odst. 3 |
| Fences | 146/2024 § 13 |
| Utility connections | 146/2024 § 12, § 40, § 41, § 45 |
| Cesspits and wells | 146/2024 § 42, § 79, příloha 8 část 10 |
| Quality of living (pohoda bydlení, from 1 Jan 2027) | 283/2021 § 144c |

## Building design

| Topic | Place | Standard to look up |
|---|---|---|
| Structure, foundations | 283/2021 § 146; 146/2024 § 16, § 17, § 18 | Eurocodes, binding: see below |
| Room sizes and heights | 283/2021 § 13 písm. l); 146/2024 § 38, § 39 | 73 4301 |
| Daylight, ventilation | 146/2024 § 19, § 20 | 73 0580-1 |
| Thermal protection, moisture, radon | 146/2024 § 22 | 73 0540-2, 73 0601 |
| Noise and vibration | 146/2024 § 21; 272/2011 § 11, § 12 | 73 0532 |
| Stairs and ramps | 146/2024 § 31, příloha 5 | 73 4130 |
| Railings, window sills | 146/2024 § 34 | 74 3305 |
| Accessibility | 146/2024 § 29, § 49 | 73 4001, binding: see below |
| Water, sewer, gas, electricity | 146/2024 § 40, § 41, § 43, § 45 | |
| Chimneys and flues | 146/2024 § 48; 23/2008 § 8 | 73 4201 |
| Lightning protection | 146/2024 § 26 | |
| Garages | 146/2024 § 58, § 38 odst. 3; 23/2008 § 21 | 73 0804 (fire), 73 6058 |
| EV charging | 146/2024 § 61, § 61a | |
| Existing buildings: relaxed requirements | 283/2021 § 137 odst. 4 and 5 | |

## Fire safety

House: 23/2008 § 15, příloha 4 (extinguishers), příloha 5 (smoke alarms). Garage: § 21. Distances: § 11.
Access for fire engines: § 12, příloha 3. The decree makes the standards in its příloha 1 binding, for
houses mainly ČSN 73 0833, 73 0802 and 73 0810, for separate garages ČSN 73 0804.

## Energy

New buildings must be nearly zero-energy: 406/2000 § 7. The certificate (PENB): 406/2000 § 7a.
Requirements and calculation: 264/2020 § 6, příloha 1.

## Which ČSN has what force

Read the citing law first, then look the standard up with `csn.py`.

1. **Binding, because the law says "in accordance with the standard".** In 146/2024, příloha 14 names
   them: § 16 (Eurocodes: ČSN EN 1990 ed. 2, the EN 1991 parts and EN 1998-1 with national annexes, and
   ČSN 73 0040), § 29 odst. 1 (ČSN 73 4001) and § 93 (ČSN 73 0205). In 23/2008, příloha 1 names them.
2. **Presumed enough.** 146/2024 § 94 lists requirements that count as met when the standard designated
   for them in the ÚNMZ bulletin (Věstník) is met. Another solution is allowed if it is shown to be as
   good. Don't claim that a particular standard is designated without checking the bulletin.
3. **Voluntary.** Everything else, unless a contract or the permit requires it.

From 1 January 2027, 283/2021 § 152a says the same in the act: only the designated parts of standards
are binding, and only where a regulation refers to them. Its odst. 6 also allows an equivalent solution.

The edition a law names can be older than the newest valid one. ČSN EN 1990 has an ed. 3, for example,
while 146/2024 names ed. 2. Report both.
