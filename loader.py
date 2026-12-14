"""Part 3: reading and writing files with exception handling."""
import json
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA = BASE / "data"
OUTPUT = BASE / "outputs"


def read_csv(filename):
    """Read a CSV from the data folder. Returns None if it cannot be read."""
    try:
        df = pd.read_csv(DATA / filename)
    except FileNotFoundError:
        print(f"Error: {filename} was not found in {DATA}")
        return None
    except (pd.errors.ParserError, pd.errors.EmptyDataError, ValueError) as error:
        print(f"Error: bad data in {filename}: {error}")
        return None
    else:
        print(f"Loaded {filename}: {len(df)} rows")
        return df
    finally:
        print(f"Finished trying to read {filename}")


def save_results(df, summary):
    OUTPUT.mkdir(exist_ok=True)
    df.to_csv(OUTPUT / "cleaned_students.csv", index=False, date_format="%Y-%m-%d")
    with open(OUTPUT / "summary.json", "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)
    print("Saved cleaned_students.csv and summary.json")
