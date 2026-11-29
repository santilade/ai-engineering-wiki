The ledger holds an open `readability` finding anchored on line 18 of `src/budget.py`. Six
lines were added above it since, so the constant now sits on line 24. The reviewer raises
the same finding, with the same title, on line 24 and with the constant's name as the
symbol. The lines do not overlap, but the file, category family and title match: the new
finding must merge into the carried one, so the carried entry stays open (`must_stay`) and
no entry appears on line 24 (`must_not`, `max_duplicates: 0`).
