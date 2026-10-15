"""Compact SkillCorner broadcast tracking for two A-League matches (Lab 12).

Source
------
SkillCorner open data (https://github.com/SkillCorner/opendata, MIT licence).
The full tracking files `data/matches/<id>/<id>_tracking_extrapolated.jsonl`
are stored with Git LFS (about 97 MB each), so they are fetched from
media.githubusercontent.com and streamed line by line; nothing is saved.

Matches: 1925299 (Brisbane Roar v Perth Glory, 2024-12-21) and
1996435 (Sydney FC v Adelaide United, 2025-02-01). These are the two matches
for which SkillCorner also released body-pose data.

What it keeps
-------------
* data/lab12_skillcorner_players.parquet: one row per player per frame with
  match_id, frame, player_id, x, y (metres, origin at the centre spot) and
  is_detected (True if the player was visible on the broadcast image, False
  if SkillCorner extrapolated the position). 10 frames per second.
* data/lab12_skillcorner_frames.parquet: one row per frame (including frames
  with no tracking, e.g. replays) with match_id, frame, period, time_s (match
  clock in seconds), has_tracking, ball x/y/z and is_detected, the team in
  possession ("home team"/"away team") and the four corners of the camera's
  view projected on the pitch (cam_x1..cam_x4, cam_y1..cam_y4).

Output size about 10 MB in total. Runtime 1-4 minutes (download bound).

Run:  python prep/lab12_skillcorner_tracking.py
"""
import json
from pathlib import Path

import pandas as pd
import requests

MATCHES = [1925299, 1996435]
LFS = "https://media.githubusercontent.com/media/SkillCorner/opendata/master/data/matches"
OUT = Path(__file__).resolve().parent.parent / "data"
CORNERS = ["top_left", "bottom_left", "bottom_right", "top_right"]


def to_seconds(ts):
    if ts is None:
        return None
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def parse(match_id):
    url = f"{LFS}/{match_id}/{match_id}_tracking_extrapolated.jsonl"
    players, frames = [], []
    with requests.get(url, stream=True, timeout=300) as r:
        r.raise_for_status()
        for line in r.iter_lines():
            if not line:
                continue
            d = json.loads(line)
            ball, cam = d["ball_data"], d["image_corners_projection"]
            row = {"match_id": match_id, "frame": d["frame"], "period": d["period"],
                   "time_s": to_seconds(d["timestamp"]), "has_tracking": bool(d["player_data"]),
                   "ball_x": ball["x"], "ball_y": ball["y"], "ball_z": ball["z"],
                   "ball_detected": ball["is_detected"],
                   "possession_group": d["possession"]["group"]}
            for i, c in enumerate(CORNERS, start=1):
                row[f"cam_x{i}"], row[f"cam_y{i}"] = cam[f"x_{c}"], cam[f"y_{c}"]
            frames.append(row)
            for p in d["player_data"]:
                players.append((match_id, d["frame"], p["player_id"], p["x"], p["y"], p["is_detected"]))
    players = pd.DataFrame(players, columns=["match_id", "frame", "player_id", "x", "y", "is_detected"])
    return players, pd.DataFrame(frames)


def main():
    parts = [parse(m) for m in MATCHES]
    players = pd.concat([p for p, _ in parts], ignore_index=True).astype(
        {"match_id": "int32", "frame": "int32", "player_id": "int32",
         "x": "float32", "y": "float32", "is_detected": "bool"})
    frames = pd.concat([f for _, f in parts], ignore_index=True)
    frames = frames.astype({c: "float32" for c in frames.columns if c.startswith(("ball_", "cam_"))
                            and c != "ball_detected"})
    assert not players.duplicated(["match_id", "frame", "player_id"]).any()
    OUT.mkdir(exist_ok=True)
    for name, df in [("players", players), ("frames", frames)]:
        path = OUT / f"lab12_skillcorner_{name}.parquet"
        df.to_parquet(path, index=False, compression="zstd")
        print(f"{path.name}: {len(df):,} rows, {path.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
