"""Merge and clean all CSV and Excel files in a folder.

Usage: python data_merger.py FOLDER [-o merged.csv or merged.xlsx]
Excel files need openpyxl. Every sheet is read.
"""
import argparse
from pathlib import Path

import pandas as pd


def clean(df):
    df.columns = df.columns.astype(str).str.strip().str.lower()
    for col in df.columns:
        df[col] = df[col].str.strip()
    return df.replace("", pd.NA).dropna(how="all")


def read_clean(path):
    # Read everything as text so IDs like 00123 keep their zeros
    if path.suffix.lower() == ".xlsx":
        sheets = pd.read_excel(path, sheet_name=None, dtype=str).values()
    else:
        sheets = [pd.read_csv(path, dtype=str, encoding="utf-8-sig")]
    return pd.concat([clean(df) for df in sheets], ignore_index=True)


def main():
    parser = argparse.ArgumentParser(description="Merge and clean CSV and Excel files.")
    parser.add_argument("folder", type=Path, help="folder containing CSV or Excel files")
    parser.add_argument("-o", "--output", type=Path, default=Path("merged.csv"))
    args = parser.parse_args()

    files = sorted(
        f for f in args.folder.glob("*")
        if f.suffix.lower() in (".csv", ".xlsx")
        and not f.name.startswith("~$")  # Excel lock files
        and f.resolve() != args.output.resolve()
    )
    if not files:
        raise SystemExit(f"No CSV or Excel files found in {args.folder}")

    frames = []
    for f in files:
        try:
            df = read_clean(f)
        except Exception as e:  # one bad file should not stop the rest
            print(f"Skipped {f.name}: {e}")
            continue
        print(f"Read {f.name}: {len(df)} rows")
        frames.append(df)

    if not frames:
        raise SystemExit("None of the files could be read.")

    merged = pd.concat(frames, ignore_index=True)
    before = len(merged)
    merged = merged.drop_duplicates()
    if args.output.suffix.lower() == ".xlsx":
        merged.to_excel(args.output, index=False)
    else:
        merged.to_csv(args.output, index=False)
    print(f"Removed {before - len(merged)} duplicates")
    print(f"Saved {len(merged)} rows to {args.output}")


if __name__ == "__main__":
    main()
