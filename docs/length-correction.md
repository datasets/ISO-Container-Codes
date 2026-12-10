# Length correction evidence

Primary source: [Bureau International des Containers, Size & Type Code](https://www.bic-code.org/size-type-code/), Table 1, checked 10 December 2026. The table identifies character code 4 with length 12,192 mm / 40 ft. Its explanation identifies the first size-code character as length, separately from the height/width character and type characters.

The correction changes 14 length cells, all in codes whose first character is 4. Thirteen held 45; 45G4 held 0. No row, description, height, code or group changes. Both CSV files retain CRLF line endings. The test checks the verified rule for every code starting with 4, without extrapolating mappings for other prefixes.

This narrow length inference does not validate any entire size/type code or group relationship. In particular, issue #6 (missing groups 42TN and L5RT) is unresolved, and both those group assignments remain unchanged. No source licence is inferred from this correction; the existing source-rights qualifications remain in README and datapackage.json.
