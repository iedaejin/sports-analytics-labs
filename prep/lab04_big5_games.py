"""Build data/lab04_big5_games.csv.gz for Lab 04 (home advantage and ghost games).

Source
    Transfermarkt datasets (dcaribou), public release, licence CC0:
    https://github.com/dcaribou/transfermarkt-datasets
    File: games.csv.gz from https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data
    (about 80,000 matches of every competition; the bucket needs a browser
    User-Agent header). Credit "Transfermarkt datasets (dcaribou), CC0".

What it keeps
    Domestic-league matches of the Premier League (GB1), LaLiga (ES1),
    Serie A (IT1), Bundesliga (L1) and Ligue 1 (FR1), every season in the
    release, with the columns Lab 04 uses: game_id, competition_id,
    competition_type, season, date, home/away club ids and names, home/away
    goals and attendance. Matches without a score (not yet played) are dropped.

Why
    The notebook used to download the full file from the bucket in class.
    A fixed copy keeps the lab working if the bucket is slow or changes.

Runtime
    10-60 seconds, depending on the connection.

Usage
    python prep/lab04_big5_games.py            # from the repo root
"""
from datetime import date
from pathlib import Path

import pandas as pd

TM = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data"
UA = {"User-Agent": "Mozilla/5.0"}
BIG5 = ["GB1", "ES1", "IT1", "L1", "FR1"]
COLS = ["game_id", "competition_id", "competition_type", "season", "date",
        "home_club_id", "away_club_id", "home_club_name", "away_club_name",
        "home_club_goals", "away_club_goals", "attendance"]
OUT = Path(__file__).resolve().parents[1] / "data" / "lab04_big5_games.csv.gz"


def main():
    games = pd.read_csv(f"{TM}/games.csv.gz", storage_options=UA)
    df = games[games.competition_id.isin(BIG5)
               & (games.competition_type == "domestic_league")][COLS]
    df = df.dropna(subset=["home_club_goals", "away_club_goals"])
    df = df.reset_index(drop=True)            # keep the source order: the notebook sorts by date
    assert df.game_id.is_unique
    for c in ["home_club_goals", "away_club_goals"]:
        df[c] = df[c].astype(int)
    df.to_csv(OUT, index=False, compression="gzip")
    print(f"{len(df):,} matches, seasons {df.season.min()}-{df.season.max()}, "
          f"last match {df.date.max()}; retrieved {date.today()}")
    print(df.groupby("competition_id").size().to_string())
    print(f"Wrote {OUT} ({OUT.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
