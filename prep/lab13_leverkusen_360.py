"""Build the compact StatsBomb 360 pass file used in Lab 13 (Bayer Leverkusen 2023/24).

Source
    StatsBomb open data, 1. Bundesliga 2023/24 (competition 9, season 281):
    https://github.com/statsbomb/open-data. The release contains Leverkusen's 34
    league matches only, each with event data and 360 freeze frames. The 360 files
    are about 8 MB per match (about 270 MB in total), too heavy to download inside
    the notebook, so this script reduces them to one row per pass.

What it keeps
    One row per *completed open-play pass* (corners, free kicks, throw-ins, goal
    kicks and kick-offs are dropped) by either team that has a 360 freeze frame:
      match_id, event_id, team, player, period, minute, play_pattern,
      x, y, end_x, end_y            pass start and end (StatsBomb yards, 120 x 80,
                                    attacking left to right for the passing team)
      n_teammates_visible, n_opp_visible
                                    outfield players visible in the frame
      n_opp_ahead                   visible outfield opponents goal-side of the ball
                                    (x greater than the pass start)
      n_opp_bypassed                visible outfield opponents with x strictly
                                    between pass start and pass end (0 for
                                    backward passes): a simple "packing" count
      n_opp_within_5                visible opponents within 5 yards of the passer
                                    (how much pressure the passer was under)
    Only opponents inside the camera's visible area are counted, so all counts
    are lower bounds.

Known quirk
    In three matches (StatsBomb ids 3895158, 3895266, 3895309 at the time of
    writing) the event ids in the 360 file do not match those in the event file,
    so no pass can be linked and those matches are absent from the output. The
    script prints the matches it could not link.

Output
    ../data/lab13_leverkusen_360_passes.csv  (about 2-3 MB)

Runtime
    About 1-2 minutes on a home connection (34 matches, 8 parallel downloads).

Usage
    python lab13_leverkusen_360.py
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import requests

BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data/"
COMP, SEASON = 9, 281
OUT = Path(__file__).resolve().parent.parent / "data" / "lab13_leverkusen_360_passes.csv"
SET_PIECES = {"Corner", "Free Kick", "Throw-in", "Goal Kick", "Kick Off"}


def get_json(path):
    r = requests.get(BASE + path, timeout=120)
    r.raise_for_status()
    return r.json()


def match_passes(match_id):
    events = get_json(f"events/{match_id}.json")
    frames = {f["event_uuid"]: f["freeze_frame"] for f in get_json(f"three-sixty/{match_id}.json")}
    rows = []
    for e in events:
        if e["type"]["name"] != "Pass" or e["id"] not in frames:
            continue
        p = e["pass"]
        if "outcome" in p or p.get("type", {}).get("name") in SET_PIECES:
            continue  # incomplete pass or set piece
        (x, y), (ex, ey) = e["location"], p["end_location"]
        ff = frames[e["id"]]
        opp = np.array([f["location"] for f in ff if not f["teammate"] and not f["keeper"]]).reshape(-1, 2)
        team = [f for f in ff if f["teammate"] and not f["keeper"] and not f["actor"]]
        rows.append({
            "match_id": match_id, "event_id": e["id"], "team": e["team"]["name"],
            "player": e["player"]["name"], "period": e["period"], "minute": e["minute"],
            "play_pattern": e["play_pattern"]["name"],
            "x": x, "y": y, "end_x": ex, "end_y": ey,
            "n_teammates_visible": len(team), "n_opp_visible": len(opp),
            "n_opp_ahead": int((opp[:, 0] > x).sum()),
            "n_opp_bypassed": int(((opp[:, 0] > x) & (opp[:, 0] < ex)).sum()) if ex > x else 0,
            "n_opp_within_5": int((np.hypot(opp[:, 0] - x, opp[:, 1] - y) <= 5).sum()),
        })
    return rows


def main():
    matches = get_json(f"matches/{COMP}/{SEASON}.json")
    ids = [m["match_id"] for m in matches]
    with ThreadPoolExecutor(max_workers=8) as ex:
        out = [r for rows in ex.map(match_passes, ids) for r in rows]
    df = pd.DataFrame(out)
    for c in ["x", "y", "end_x", "end_y"]:
        df[c] = df[c].round(1)
    OUT.parent.mkdir(exist_ok=True)
    df.to_csv(OUT, index=False)
    print(f"{df.match_id.nunique()} of {len(ids)} matches linked, {len(df):,} passes -> "
          f"{OUT} ({OUT.stat().st_size / 1e6:.1f} MB)")
    print("Matches with no linkable 360 frames:", sorted(set(ids) - set(df.match_id)))


if __name__ == "__main__":
    main()
