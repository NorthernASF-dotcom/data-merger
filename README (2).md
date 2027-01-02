# Data Merger

Merge a folder of CSV and Excel (.xlsx) files into one clean file.

## What it does
- Combines files and every Excel sheet, matching columns by name (ignoring capitals and extra spaces)
- Trims spaces and removes empty rows and exact duplicates
- Skips files it can't read and tells you why
- Saves the result as CSV or Excel

## Install
    pip install pandas openpyxl

On Termux:

    pkg install tur-repo
    pkg install python-pandas
    pip install openpyxl

## Use
    python data_merger.py FOLDER -o report.xlsx

Without `-o`, the result is saved as `merged.csv`.

## Example output
    Read a.csv: 2 rows
    Read b.csv: 2 rows
    Removed 1 duplicates
    Saved 3 rows to report.xlsx

## Limitations
- Doesn't read subfolders or old .xls files
