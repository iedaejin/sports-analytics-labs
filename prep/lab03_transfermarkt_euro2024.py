"""Build the Transfermarkt files used in Lab 03 (Euro 2024 player matching).

Source
    Transfermarkt datasets (dcaribou), public release, licence CC0:
    https://github.com/dcaribou/transfermarkt-datasets
    Files: players.csv.gz and player_valuations.csv.gz from
    https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data (the bucket needs
    a browser User-Agent header). Credit "Transfermarkt datasets (dcaribou), CC0".

What it keeps
    data/lab03_tm_players.csv.gz
        Every Transfermarkt player (all nationalities, so the lab's search for
        unmatched players still finds namesakes elsewhere), with only the
        columns Lab 03 uses: player_id, name, date_of_birth,
        country_of_citizenship, position, international_caps and
        market_value_in_eur (the current value at retrieval).
    data/lab03_tm_valuations.csv.gz
        Every market valuation (all dates) of players whose country of
        citizenship is one of the 24 Euro 2024 nations ("Türkiye" and "Turkey"
        both kept): player_id, date, market_value_in_eur. The lab only joins
        valuations to players matched within those nationalities.

Why
    The notebook used to download the full files (about 50,000 players and
    650,000 valuations, 26 columns for players) from the bucket in class. A fixed copy keeps the lab
    working if the bucket is slow or changes.

Runtime
    10-60 seconds, depending on the connection.

Usage
    python prep/lab03_transfermarkt_euro2024.py      # from the repo root
"""
from datetime import date
from pathlib import Path

import pandas as pd

TM = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data"
UA = {"User-Agent": "Mozilla/5.0"}
EURO2024 = ["Albania", "Austria", "Belgium", "Croatia", "Czech Republic", "Denmark",
            "England", "France", "Georgia", "Germany", "Hungary", "Italy",
            "Netherlands", "Poland", "Portugal", "Romania", "Scotland", "Serbia",
            "Slovakia", "Slovenia", "Spain", "Switzerland", "Turkey", "Türkiye", "Ukraine"]
PLAYER_COLS = ["player_id", "name", "date_of_birth", "country_of_citizenship",
               "position", "international_caps", "market_value_in_eur"]
DATA = Path(__file__).resolve().parents[1] / "data"


def main():
    tm = pd.read_csv(f"{TM}/players.csv.gz", storage_options=UA)
    vals = pd.read_csv(f"{TM}/player_valuations.csv.gz", storage_options=UA)
    missing = set(EURO2024) - set(tm.country_of_citizenship) - {"Turkey", "Türkiye"}
    assert not missing, f"country names changed in the source: {missing}"

    keep = tm[PLAYER_COLS]                    # source order, all players
    assert keep.player_id.is_unique
    euro_ids = tm.player_id[tm.country_of_citizenship.isin(EURO2024)]
    v = vals[vals.player_id.isin(euro_ids)][["player_id", "date", "market_value_in_eur"]]

    keep.to_csv(DATA / "lab03_tm_players.csv.gz", index=False, compression="gzip")
    v.to_csv(DATA / "lab03_tm_valuations.csv.gz", index=False, compression="gzip")
    print(f"{len(keep):,} players; {len(v):,} of {len(vals):,} valuations; "
          f"last valuation {v.date.max()}; retrieved {date.today()}")
    for name in ["lab03_tm_players.csv.gz", "lab03_tm_valuations.csv.gz"]:
        print(f"Wrote data/{name} ({(DATA / name).stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
