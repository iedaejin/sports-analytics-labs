"""Build data/lab14_fourth_downs.csv.gz for Lab 14 (fourth-down decisions).

Source
    nflverse play-by-play, 1999 to the last completed season, downloaded with
    `nflreadpy.load_pbp(season)` (one ~20 MB parquet file per season, CC-BY 4.0).

What it keeps
    Every play with down == 4 (regular season and playoffs), and only the
    columns Lab 14 needs: game and play ids, situation (quarter, clock, score,
    field position, yards to go, timeouts), the play type, the outcome flags
    (conversion, field-goal result, touchdown) and the nflverse model values
    `ep`, `epa`, `wp`, `wpa`. About 4,000-4,500 rows per season, ~120,000 in total.
    The output is a gzip CSV of a few MB.

Runtime
    About 5-10 minutes, almost all of it downloading ~550 MB of play-by-play.
    Peak memory is about 1 GB (one season at a time; caching is switched off).

Usage
    python prep/lab14_fourth_downs.py            # from the repo root
"""
from pathlib import Path
import time

import pandas as pd
import nflreadpy as nfl
from nflreadpy.config import update_config

FIRST, LAST = 1999, 2025
COLS = ["game_id", "play_id", "season", "season_type", "week", "home_team",
        "posteam", "defteam", "qtr", "game_seconds_remaining",
        "half_seconds_remaining", "down", "ydstogo", "yardline_100", "goal_to_go",
        "score_differential", "posteam_timeouts_remaining",
        "defteam_timeouts_remaining", "play_type", "yards_gained",
        "fourth_down_converted", "fourth_down_failed", "field_goal_result",
        "kick_distance", "touchdown", "ep", "epa", "wp", "wpa"]

OUT = Path(__file__).resolve().parents[1] / "data" / "lab14_fourth_downs.csv.gz"


def main():
    update_config(cache_mode="off")
    parts = []
    for season in range(FIRST, LAST + 1):
        t0 = time.time()
        pbp = nfl.load_pbp(season).select(COLS)
        fourth = pbp.filter(pbp["down"] == 4).to_pandas()
        parts.append(fourth)
        print(f"{season}: {len(fourth):5d} fourth-down plays ({time.time() - t0:.0f} s)")
    out = pd.concat(parts, ignore_index=True)
    for c in ["ep", "epa", "wp", "wpa"]:
        out[c] = out[c].round(4)
    OUT.parent.mkdir(exist_ok=True)
    out.to_csv(OUT, index=False, compression="gzip")
    print(f"Wrote {OUT} ({len(out):,} rows, {OUT.stat().st_size / 1e6:.1f} MB)")


if __name__ == "__main__":
    main()
