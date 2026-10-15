"""Build a compact copy of Metrica Sports Sample Game 2 tracking data for Lab 10.

Source
    Metrica Sports sample data, https://github.com/metrica-sports/sample-data
    (Sample_Game_2_RawTrackingData_{Home,Away}_Team.csv, 25 Hz, ~30 MB each).
    Players are anonymised. Credit Metrica Sports.

What it keeps
    data/lab10_metrica_g2_tracking.parquet
        Both teams and the ball, downsampled from 25 Hz to 5 Hz (every 5th
        frame, keeping the original frame number). Coordinates stay in
        Metrica's normalised units (0-1 on each axis, origin top-left);
        the notebook converts them to metres. Columns: period, frame, time,
        Home_<n>_x/_y, Away_<n>_x/_y, ball_x/_y. The events file is small and
        is read live by the notebook.

Why
    The two raw files are ~60 MB and can take more than a minute to download,
    which would break the notebook's runtime budget.

Runtime
    30 seconds to 3 minutes, depending on the connection.

Usage
    python prep/lab10_metrica_tracking.py
"""
from pathlib import Path

import pandas as pd

RAW = ("https://raw.githubusercontent.com/metrica-sports/sample-data/master/data/"
       "Sample_Game_2/Sample_Game_2_RawTrackingData_{}_Team.csv")
OUT = Path(__file__).resolve().parent.parent / "data"
STEP = 5  # keep every 5th frame: 25 Hz -> 5 Hz


def read_team(team):
    df = pd.read_csv(RAW.format(team), skiprows=2)
    cols, names = list(df.columns), []
    for i, c in enumerate(cols):
        if c.startswith("Player"):
            names.append(f"{team}_{c[6:].strip()}_x")  # the raw header has "Player 26"
        elif c.startswith("Unnamed") and cols[i - 1].startswith(("Player", "Ball")):
            names.append(names[-1][:-1] + "y")
        elif c == "Ball":
            names.append("ball_x")
        else:
            names.append({"Period": "period", "Frame": "frame", "Time [s]": "time"}[c])
    df.columns = names
    return df.set_index(["period", "frame", "time"])


def main():
    OUT.mkdir(exist_ok=True)
    home, away = read_team("Home"), read_team("Away")
    away = away.drop(columns=["ball_x", "ball_y"])
    both = home.join(away).reset_index()
    both = both[(both.frame - 1) % STEP == 0].copy()
    num = [c for c in both.columns if c.endswith(("_x", "_y"))]
    both[num] = both[num].astype("float32").round(4)
    both.to_parquet(OUT / "lab10_metrica_g2_tracking.parquet", index=False)
    print(f"{len(both):,} frames x {both.shape[1]} columns written")


if __name__ == "__main__":
    main()
