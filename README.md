<a className="gh-badge" href="https://datahub.io/core/ISO-Container-Codes"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

# ISO 6346 Container Type Codes

Shipping containers carry a four-character ISO 6346 code for its size and type: 22G1 is a standard 20-foot box and 45G1 a 40-foot high cube. This is a list of 716 of these codes, with the length, height and group of each, as used in international trade and electronic shipping messages. Refrigerated containers alone have 151.

Column definitions and types are in `datapackage.json`.

## Common container codes

| Code | Container | Length | Height |
|---|---|---|---|
| 22G1 | Standard box | 20 ft | 8.5 ft |
| 42G1 | Standard box | 40 ft | 8.5 ft |
| 45G1 | High cube | 40 ft | 9.5 ft |
| L5G1 | High cube | 45 ft | 9.5 ft |
| 22R1 | Refrigerated | 20 ft | 8.5 ft |
| 45R1 | Refrigerated high cube | 40 ft | 9.5 ft |
| 22U1 | Open top | 20 ft | 8.5 ft |
| 22P1 | Flat rack | 20 ft | 8.5 ft |
| 22T1 | Tank | 20 ft | 8.5 ft |

## Data

The data is compiled by hand. There is no script that updates it. It was put together between December 2015 and February 2020, with corrections to some lengths, three heights and four types in December 2026. New or changed codes since the original compilation are not included.

There are two files. Both use Windows line endings (CRLF).

`data/iso-container-codes.csv` has 716 rows, one per size and type code, with 5 columns:

| Column | Meaning |
|---|---|
| `code` | The 4-character ISO 6346 size and type code, for example `22G1`. The first character is the length, the second is the width and height (coded), and the last two describe the type. Not every code starts with two digits (see the limitations). `code` is not unique |
| `description` | The container type in words, for example `Dry Bulk` |
| `length` | External length in feet. Empty where none is given (2 rows: `8888` Uncontainerised and `2650`) |
| `height` | External height in feet, for example `8.5` or `9.5`. Empty where none is given (10 rows) |
| `group` | The code of the group the container belongs to. These are the codes in `data/iso-container-groups.csv`, and they are the codes used in electronic shipping messages |

`data/iso-container-groups.csv` has 28 rows with 2 columns, `code` (unique) and `description`, for example `20 BULK CONTAINER`.

### Length correction (December 2026)

[BIC's size-code table][bic] assigns length code character `4` to 40 feet (12,192 mm). We corrected the length field to `40` for `45H5`, `45H6`, `45R0`, `45R2`, `45R3`, `45RE`, `45RS`, `45H2`, `45RT`, `45H0`, `45H1`, `45HI` and `45HR` (previously `45`), plus `45G4` (previously `0`). The first character encodes length; the second character `5` does not mean 45 feet. This changes only the length field and does not establish that the remaining type and group mappings are correct. See [the correction evidence](docs/length-correction.md).

### Height corrections (December 2026)

[BIC's size-code table][bic] assigns second character `5` to a height of 9 feet 6 inches (2,896 mm). `25G0`, `L5G0` and `L5G1` had 9 feet and now have `9.5`.

### Type corrections (December 2026)

Four codes had the wrong type and now follow the [ISO 6346 list on Wikipedia][wp]: `22U6` and `42U6` are hard-top containers (listed as standard dry), `22V3` is ventilated (standard dry) and `42P6` is a space-saver flat rack (open top). About 20 codes on that list, such as `42H0` and `45U1`, are missing here.

### Known limitations

These remain in the data:

* According to [Wikipedia][wp], in the 2022 edition of ISO 6346 a first character of `5` means 45 feet and replaces `L`. The codes here use the older `L`.
* `code` is not unique: `42HR` appears in two rows, once with group `42HR` ("Insulated (Conair)") and once with group `42RT`.
* 45 codes start with a letter (for example `L5G0`, `M2G0`) and 3 have a letter second (`4CG0`, `4CG1`, `4CGP`).
* Other rows retain unexplained lengths (`3399` has length 23, `2650` has no length, `12TR` has length 42). The December 2026 length correction addresses only codes starting with `4`.
* 16 all-digit codes with second character `5`, such as `4500`, have a height of 8.5 or 9 feet, where [BIC's table][bic] gives 9.5; three with second character `4` (`2410`, `4410`, `9400`) have 9.5, where it gives 9. We have not found the source of these heights, so they are unchanged.
* The description of group `22BU` ends with a tab character.
* The data is not complete or checked against the current standard. It was made before ISO 6346:2022 was published.
* The original provenance of each row is not recorded (see Data sources); the December 2026 length correction is sourced separately.
* The codes are text, as `datapackage.json` says. Some are made only of digits (for example `3399`). With pandas, read them as text: `pd.read_csv("data/iso-container-codes.csv", dtype=str)`.

## Data sources

There is no script and no record of how the original rows were made. The December 2026 length correction follows BIC Table 1; other original fields retain the provenance limitations below. This is what we could establish.

* [Container Container][cc], a shipping container sales company (now Parsons Containers). The group list in `iso-container-groups.csv` matches the table on this page for most groups, with a length number added at the front of each description. Most of the rows in `iso-container-codes.csv` are not on this page, and the page has no length or height. Licence: unclear (see [License](#license)).
* [Wikipedia, "ISO 6346"][wp] has a table of size and type codes with the same codes as the Container Container table. We could not establish whether any rows were taken from it. Licence: [CC BY-SA 4.0][ccbysa], if rows were taken (see [License](#license)).
* [shippingcontainers24.com][sc24] has the same list. The original page is gone; the link is to an Internet Archive copy. We could not establish whether it was used. Licence: unclear (we found no terms).
* [ISO 6346:2022][iso], the standard (paid; the ISO site refuses scripts, so this link could not be checked automatically). The [BIC (Bureau International des Containers) page on size and type codes][bic] explains the structure of the codes. The size and type code list is part of the standard. We could not establish whether rows here come from it. Licence: unclear (ISO says reproduction needs its written permission).

Original changes made to the source data: not recorded. The December 2026 length corrections are documented above. The Container Container table has no length or height columns, and the group descriptions here have a length number added at the front. We could not tell where the length and height values come from, or how the other rows were made.

Not endorsed by, or affiliated with, Container Container, Parsons Containers, Wikipedia, ISO or BIC.

[cc]: https://www.containercontainer.com/iso6346/
[wp]: https://en.wikipedia.org/wiki/ISO_6346
[ccbysa]: https://creativecommons.org/licenses/by-sa/4.0/
[sc24]: https://web.archive.org/web/20161028170916/http://www.shippingcontainers24.com/general/iso-6346-codes/
[iso]: https://www.iso.org/standard/83558.html
[bic]: https://www.bic-code.org/size-type-code/

## Preparation

This is a frozen snapshot dated 10 December 2026 of the manually compiled data, including the length, height and type corrections above. There is no automatic data refresh.

The data is edited by hand in the two CSV files. There is no script or GitHub workflow that updates them automatically. A check-on-push workflow runs the length regression and CSV/schema validation. Keep the CRLF line endings and the column order when editing, and update `datapackage.json` if columns change.

## License

The licence of this data is unclear. What we checked:

* Container Container: the page of the ISO 6346 table has no licence. Its footer said "All rights reserved" in 2015 and now says "Copyright © Parsons Containers". We found no permission to copy the table.
* Wikipedia: its text is under CC BY-SA 4.0, which would need credit and sharing under the same licence. That does not fit the PDDL. We could not establish whether its table was used.
* ISO: ISO says all its publications are protected by copyright and that "any use, including reproduction requires our written permission". We could not read the paid standard to compare it with these rows.
* shippingcontainers24.com: we found no terms.

We could not establish where most of the rows come from, so we cannot say whether they may be released under an open licence. Do not rely on this data being in the public domain. If you plan to use it commercially, check the terms of the sources above first.

The maintainers place only their own work (for example the selection and arrangement of the rows and the CSV format) under the [Public Domain Dedication and License (PDDL)](https://opendatacommons.org/licenses/pddl/1.0/). This does not cover the sources above. See also [ATTRIBUTION.txt](ATTRIBUTION.txt).
