# A source register for historical research

Use one row for each passage or observation that bears on a claim. Give two passages from the same document different keys and retain the shared shelfmark. This makes it possible to compare readings without treating the two entries as independent witnesses.

| Column | What to record |
|---|---|
| `source_id` | A permanent, unique key beginning with an ASCII letter. Later characters may include letters, numbers, full stops, hyphens and underscores. |
| `reference` | Repository and shelfmark, or a citation identifying the edition or study used. |
| `locator` | Folio, side and line, page and note, table and cell, or another precise location within the item. |
| `access` | Use `original`, `facsimile`, `edition`, `catalogue`, `secondary` or `unseen`. Record what you actually consulted. |
| `evidence` | Use `attested` for an explicit statement, `editorial` for a supplied reading, `inferred` for an inference or `unknown` where verification is pending. An unseen source takes `unknown`. |
| `unit` | Specify what is counted or observed. Keep persons, households, transactions and sums separate. Write `not applicable` where appropriate. |
| `uncertainty` | Identify the doubtful reading or the limit of the evidence. Include any dependence on a second witness. |
| `rights` | Use `unknown`, `restricted`, `permission`, `open` or `public-domain`. Keep the legal basis and permitted uses separately. |
| `stable_url` | Optional. Add a persistent public HTTP or HTTPS reference. Omit personal links and access parameters. |

Keep the header and column order. Save in UTF-8 with commas as separators. Enclose a field containing a comma in double quotation marks. Use text mode when importing identifiers into a spreadsheet.

## Local check

With Python 3.9 or later, place `sources.csv` and `check_register.py` in the same directory, then run the following command there.

```sh
python3 check_register.py sources.csv
```

To check the empty form, add `--template`. Exit status 0 means the structural checks passed, 1 means the table needs attention and 2 means the file could not be read. The script uses only the Python standard library. No documents are uploaded. It checks the fields and identifiers. Historical interpretation, accuracy, licensing and independence of witnesses still require a reader’s judgement.
