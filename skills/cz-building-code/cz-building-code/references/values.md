# Common limits for houses

Checked against e-Sbírka on 26 December 2026: act 283/2021 in the version for 1 January 2027 (these
limits read the same in the December 2026 version), decree 146/2024 in the version of 1 July 2026, and
decree 23/2008 in the version of 1 January 2025.

- **Confirm before relying on a value.** Run `python3 scripts/esbirka.py get <law> "<place>"` with the
  law and place from the Source column. The conditions here are shortened.
- **The 146/2024 rows will go stale.** A government regulation replaces that decree by the end of 2027
  (see `legal-status.md`). Once it is out, don't use those rows.
- A municipality's plan can set stricter or different rules, and Prague and regional capitals can have
  their own regulations.
- Nothing here comes from a ČSN. Where a law leaves the number to a standard, such as stair and railing
  dimensions, U-values or fire distances, there is no row: see `topics.md` for the standard.

## Definitions

| What | Limit | Conditions | Source |
|---|---|---|---|
| Family house (rodinný dům) | at most 3 flats, 2 storeys above ground, 1 below, plus an attic or a set-back 3rd storey | more than half of the floor area is for living; the 3rd storey is set back at least 2 m from the street facade | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), § 13 písm. c) |
| Habitable room (obytná místnost) | at least 8 m² | a kitchen counts from 12 m²; the only room of a flat needs 16 m² | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), § 13 písm. l) |

## No permit needed (drobná stavba)

| What | Limit | Conditions | Source |
|---|---|---|---|
| Outbuilding by a house or cottage | up to 60 m² built-up area, 5 m high | one storey and attic, cellar to 3 m, on the plot belonging to the house (pozemek zázemí stavby), at least 2 m from plot boundaries, at least 50 % of that plot still absorbs rain, not for business | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 1 písm. a) bod 1 |
| Greenhouse or pool | up to 40 m² | greenhouse to 5 m high without a cellar; at least 2 m from the boundary | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 1 písm. a) bod 2 |
| Open shelter, carport (přístřešek) | up to 40 m², 5 m high | one storey, no cellar, in the buildable area (zastavitelné území) outside public space, no animals or flammable liquids or gases | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 1 písm. a) bod 35 |
| Fence / retaining wall | fence up to 2 m, retaining wall up to 1.5 m | between plots in the buildable area | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 1 písm. a) bod 6 |
| Paved area by a house | up to 60 m² | on the plot belonging to the house | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 1 písm. a) bod 43 |
| Renewable energy source or storage | up to 100 kW installed | not water or wind power; not in specially protected areas | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 1 písm. a) bod 26 |
| Water or sewer connection | up to 100 m | approved by the owners of the land and of the network | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 1 písm. a) bod 32 |
| Never a minor structure | buildings for living; for family recreation, with one exception | – | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 1 odst. 2 |

## Simple structures (jednoduchá stavba, needs a permit)

| What | Limit | Conditions | Source |
|---|---|---|---|
| Family house or recreation house | up to 2 storeys above ground, 1 below, plus attic or set-back storey | – | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 2 odst. 1 písm. a) |
| Second small dwelling by a house | up to 80 m², 5 m high | one storey and attic, no cellar, at least 2 m from boundaries, at least 50 % of the plot absorbs rain, functionally tied to the main building | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 2 odst. 1 písm. n) |
| Minor structure too close to the boundary | becomes a simple structure | – | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), příloha 2 odst. 2 písm. h) |

## Procedure

| What | Limit | Conditions | Source |
|---|---|---|---|
| Deadline for the permit decision | 30 days (simple structures), 60 days (others) | from the start of proceedings; can be extended by 30 or 60 days | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), § 196 |
| Permit validity | 2 years | longer if the office sets it, at most 7; starting work in time extends it to 10 years | [283/2021](https://e-sbirka.gov.cz/sb/2021/283/2027-01-01), § 198 odst. 1 |

## Siting

| What | Limit | Conditions | Source |
|---|---|---|---|
| Distance from the plot boundary | at least 2 m | not towards public space, for structures up to 2 m high, or where building closer is usual in the area; an exemption is possible (§ 95) | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 11 |
| Wall on the plot boundary | no openings | except towards public space; no rainwater or snow onto the neighbour | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 11 odst. 4 |
| Business building by a house | up to 40 m², 5 m high, one building | 1 storey above ground and 1 below | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 10 odst. 3 |
| Parking for housing | 1 space per 120 m² of floor area | result rounded to whole spaces (0.5 up); garages, technical rooms and balconies don't count; the local plan can change it | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), příloha 1 část 1 |
| Shading of neighbours' windows | 45° angle | from the window of an existing habitable room; method in annex 4; not in gaps between buildings | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 20 odst. 4 |
| Well: distance from cesspit, small treatment plant or sewer connection | 12 m (low-permeability ground), 30 m (permeable) | other sources of pollution have their own distances | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), příloha 8 část 10 |

## Rooms

| What | Limit | Conditions | Source |
|---|---|---|---|
| Clear height of habitable rooms | at least 2.5 m | may drop to 2.2 m over at most half of the floor area | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 38 odst. 1 |
| Clear height in the attic | at least 2.2 m | under a sloping ceiling: over at least half of the area; parts under 1.2 m don't count as area | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 38 odst. 1 |
| Floor of a habitable room above the ground outside | at least 0.15 m above the adjoining ground, 0.5 m above groundwater | unless the room is protected from water in another way | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 18 |
| Daylight: area of window openings | at least 1/10 of the floor area | of the habitable space they light | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 20 odst. 1 |
| Ventilation of habitable rooms | 0.5 air changes per hour, or 25 m³/h per person | while people are present | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 19 odst. 2 |
| Main entrance door of a flat | at least 0.8 m clear width | – | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 39 odst. 1 |

## Safety

| What | Limit | Conditions | Source |
|---|---|---|---|
| Window sill height | at least 0.85 m for a drop over 0.5 m up to 12 m; 0.9 m above 12 m | also at least 0.2 m wide, or add a railing | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 34 odst. 5 |
| Ramp on an escape route | at most 12.5 % slope | – | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 31 odst. 1 |
| Slip resistance of stairs | friction coefficient at least 0.5; 0.6 within 40 mm of the edge | or the pendulum or slip-angle alternatives in annex 5 | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), příloha 5 |
| Smoke alarm in a family house | required, one in every flat | a second one in flats over 150 m² or on several floors | [23/2008](https://e-sbirka.gov.cz/sb/2008/23/2025-01-01), § 15 odst. 5 |
| Fire extinguisher in a family house | at least one, rated 34A or better | – | [23/2008](https://e-sbirka.gov.cz/sb/2008/23/2025-01-01), příloha 4 |

## Garages

| What | Limit | Conditions | Source |
|---|---|---|---|
| Headroom | at least 2.2 m; 2.3 m at ramp transitions and over ramps steeper than 8 % | – | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 38 odst. 3 |
| Garage as part of the house's fire compartment | when the compartment is at most 600 m² | single garage or shelter; the section doesn't say whether it covers a detached one | [23/2008](https://e-sbirka.gov.cz/sb/2008/23/2025-01-01), § 15 odst. 2 |

## Services

| What | Limit | Conditions | Source |
|---|---|---|---|
| Flue through an outer wall | only gas appliances up to 24 kW | under the safety conditions of the section; otherwise above the roof | [146/2024](https://e-sbirka.gov.cz/sb/2024/146/2026-07-01), § 48 odst. 2 |
