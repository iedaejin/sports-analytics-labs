"""Build the Lab 10 Expected Threat (xT) datasets from StatsBomb open data.

Source
    StatsBomb open data, https://github.com/statsbomb/open-data (raw JSON:
    events/<match>.json and lineups/<match>.json). Credit StatsBomb.

What it downloads
    All 380 matches of the Premier League 2015/16 (used to estimate the xT
    surface) and all 51 matches of UEFA Euro 2024 (used to value players):
    about 1.3 GB of JSON, parsed in memory and never written to disk.

What it keeps
    data/lab10_moves.parquet
        One row per ball-progressing action, with coordinates in StatsBomb's
        120 x 80 yard frame (every team attacks left to right):
        - Pass: all passes; success = no outcome recorded.
        - Carry: all carries; success = True.
        - Shot: all shots (shoot-outs excluded); goal = outcome is Goal.
        - Turnover: Dispossessed, Miscontrol and failed Dribble events
          (the ball is lost without a pass or a shot).
        set_piece flags corners, free kicks, throw-ins, goal kicks and
        kick-offs (passes) and non-open-play shots.
    data/lab10_euro2024_minutes.csv
        Euro 2024 minutes played per player (from the lineups' position
        spells), with team and primary position.

Runtime
    About 1-2 minutes with 16 download threads.

Usage
    python prep/lab10_statsbomb_moves.py
"""
from __future__ import annotations

import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data/"
OUT = Path(__file__).resolve().parent.parent / "data"
COMPETITIONS = {(2, 27): "Premier League 2015/16", (55, 282): "Euro 2024"}
SET_PIECE_PASSES = {"Corner", "Free Kick", "Throw-in", "Goal Kick", "Kick Off"}


def get_json(url, tries=4):
    for k in range(tries):
        try:
            r = requests.get(url, timeout=60)
            r.raise_for_status()
            return r.json()
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(2 * (k + 1))


def name_of(d):
    return d["name"] if isinstance(d, dict) else None


def mmss(s):
    m, sec = s.split(":")
    return int(m) + int(sec) / 60


def process_match(job):
    mid, label, want_minutes = job
    events = get_json(f"{BASE}events/{mid}.json")
    rows = []
    for e in events:
        t = e["type"]["name"]
        if e["period"] > 4 or "location" not in e:
            continue
        base = dict(match_id=mid, competition=label, team=e["team"]["name"],
                    player_id=e["player"]["id"] if "player" in e else -1,
                    x=e["location"][0], y=e["location"][1])
        if t == "Pass":
            p = e["pass"]
            rows.append(dict(base, action="Pass", end_x=p["end_location"][0],
                             end_y=p["end_location"][1], success="outcome" not in p,
                             set_piece=name_of(p.get("type")) in SET_PIECE_PASSES, goal=False))
        elif t == "Carry":
            c = e["carry"]["end_location"]
            rows.append(dict(base, action="Carry", end_x=c[0], end_y=c[1], success=True,
                             set_piece=False, goal=False))
        elif t == "Shot":
            s = e["shot"]
            rows.append(dict(base, action="Shot", end_x=None, end_y=None, success=False,
                             set_piece=name_of(s.get("type")) != "Open Play",
                             goal=name_of(s.get("outcome")) == "Goal"))
        elif t in ("Dispossessed", "Miscontrol") or (
                t == "Dribble" and name_of(e["dribble"].get("outcome")) == "Incomplete"):
            rows.append(dict(base, action="Turnover", end_x=None, end_y=None, success=False,
                             set_piece=False, goal=False))

    minutes = None
    if want_minutes:
        lineups = get_json(f"{BASE}lineups/{mid}.json")
        end = max(e["minute"] + e["second"] / 60 for e in events if e["period"] <= 4)
        minutes = []
        for team in lineups:
            for p in team["lineup"]:
                for s in p["positions"]:
                    if s.get("from_period", 1) > 4:
                        continue
                    a, b = mmss(s["from"]), min(mmss(s["to"]) if s.get("to") else end, end)
                    minutes.append(dict(player_id=p["player_id"],
                                        player=p.get("player_nickname") or p["player_name"],
                                        team=team["team_name"], position=s["position"],
                                        minutes=max(b - a, 0)))
    return rows, minutes


def main():
    t0 = time.time()
    OUT.mkdir(exist_ok=True)
    jobs = [(m["match_id"], label, label == "Euro 2024")
            for (cid, sid), label in COMPETITIONS.items()
            for m in get_json(f"{BASE}matches/{cid}/{sid}.json")]
    print(f"{len(jobs)} matches to download")
    with ThreadPoolExecutor(max_workers=16) as pool:
        results = list(pool.map(process_match, jobs))
    print(f"downloaded and parsed in {time.time() - t0:.0f} s")

    moves = pd.DataFrame([r for rows, _ in results for r in rows])
    for col in ["competition", "team", "action"]:
        moves[col] = moves[col].astype("category")
    for col in ["x", "y", "end_x", "end_y"]:
        moves[col] = moves[col].astype("float32").round(1)
    moves["match_id"] = moves.match_id.astype("int32")
    moves["player_id"] = moves.player_id.astype("int32")
    moves.to_parquet(OUT / "lab10_moves.parquet", index=False)
    print(f"moves: {len(moves):,} rows")
    print(moves.groupby(["competition", "action"], observed=True).size())

    spells = pd.DataFrame([r for _, m in results if m for r in m])
    pos = (spells.groupby(["player_id", "position"]).minutes.sum().reset_index()
           .sort_values("minutes").groupby("player_id").tail(1)
           .set_index("player_id").position)
    mins = spells.groupby("player_id").agg(player=("player", "first"), team=("team", "first"),
                                           minutes=("minutes", "sum"))
    mins["position"] = pos
    mins["minutes"] = mins.minutes.round(1)
    mins.reset_index().to_csv(OUT / "lab10_euro2024_minutes.csv", index=False)
    print(f"Euro 2024 minutes: {len(mins)} players")
    print(f"total time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
