# Offline CSV Cleanup Sample

A small, AI-assisted Python 3 example for cleaning comma-separated files locally. No network calls or third-party Python packages. This is a free sample, not a paid service.

## Run

python clean_csv.py example.csv cleaned.csv --report report.json

Trims surrounding whitespace, drops empty rows and removes exact duplicate rows after trimming. Keeps the first occurrence and preserves text such as leading zeros. Writes a UTF-8 BOM CSV and a JSON count report. Existing output paths are rejected.

For the supplied example, expect 4 input rows, 2 output rows, 1 empty row and 1 duplicate row. Example values are fictional.

## Limits

Requires command-line Python 3. Reads the whole file into memory. No XLSX, automatic encoding detection or column-specific deduplication. Defaults to UTF-8; use --encoding gb18030 only for an input known to use that encoding. Trimming is intentional and may change significant spaces. Does not sanitize spreadsheet formulas. Output CSV and report are separate writes, not an atomic transaction: a report write failure can leave a completed CSV behind. Check both results before retrying.

## Feedback

If using repository Issues after publication, describe the task, expected behavior and actual behavior with a small fictional example. Never upload customer lists, company data or other sensitive information. No support response-time or future-feature commitment is made.

## Status

Published free sample. Public download and execution were verified on 2026-12-07; this was a self-test, not evidence of independent users or sales. Publication does not itself establish demand. See the Chinese usage guide for additional details.

## Get the sample

Open **Code → Download ZIP** on this repository, extract it, and run the command above inside the extracted folder. The complete Chinese guide is [使用说明.md](使用说明.md). For feedback, [open an issue](../../issues/new) using fictional sample data only.
