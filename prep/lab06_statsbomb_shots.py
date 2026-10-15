"""Build the Lab 06 datasets from StatsBomb open data.

Source
    StatsBomb open data, https://github.com/statsbomb/open-data (raw JSON:
    events/<match>.json and lineups/<match>.json). Credit StatsBomb as the
    data source.

What it downloads
    Every match of these competitions (about 1,000 matches, ~3 GB of JSON that
    is parsed in memory and never written to disk):
    men's World Cups 2018 and 2022, Euro 2020 and 2024, Copa America 2024,
    AFCON 2023, Women's World Cups 2019 and 2023, Women's Euro 2022 and 2025,
    Premier League 2015/16 (full season), and the partial open releases of
    Bundesliga 2023/24, Ligue 1 2021/22 and 2022/23, La Liga 2020/21, MLS 2023.

What it keeps
    data/lab06_shots.parquet
        One row per shot (penalty shoot-outs excluded): ids, competition,
        team, player, time, location, end location, body part, technique,
        shot type, play pattern, under_pressure, first_time, outcome, goal,
        StatsBomb xG, and features computed from the shot's freeze frame
        (opponents inside the shot-to-posts triangle, goalkeeper position and
        distance, nearest outfield opponent, opponents within 5 yards).
    data/lab06_player_profiles.csv
        Premier League 2015/16 only: one row per player with minutes played
        (from the lineups' position spells), primary position, and per-90
        counts of on-ball and defensive actions. Players under 900 minutes
        and goalkeepers are dropped.

Runtime
    About 2-4 minutes with 16 download threads on a home connection.

Usage
    python prep/lab06_statsbomb_shots.py
"""
from __future__ import annotations

import time
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np
import pandas as pd
import requests

BASE = "https://raw.githubusercontent.com/statsbomb/open-data/master/data/"
OUT = Path(__file__).resolve().parent.parent / "data"

# (competition_id, season_id)
COMPETITIONS = [
    (43, 106), (43, 3),            # FIFA World Cup 2022, 2018
    (55, 43), (55, 282),           # UEFA Euro 2020, 2024
    (223, 282),                    # Copa America 2024
    (1267, 107),                   # African Cup of Nations 2023
    (72, 107), (72, 30),           # Women's World Cup 2023, 2019
    (53, 106), (53, 315),          # UEFA Women's Euro 2022, 2025
    (2, 27),                       # Premier League 2015/16 (full season)
    (9, 281), (7, 108), (7, 235),  # Bundesliga 23/24, Ligue 1 21/22, 22/23 (partial)
    (11, 90), (44, 107),           # La Liga 2020/21, MLS 2023 (partial)
]
PROFILE_COMPETITION = (2, 27)      # player profiles: Premier League 2015/16
MIN_MINUTES = 900

POST_L, POST_R = np.array([120.0, 36.0]), np.array([120.0, 44.0])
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


def in_triangle(p, a, b, c):
    """True if point p lies inside triangle abc (sign test)."""
    def cross(o, u, v):
        return (u[0] - o[0]) * (v[1] - o[1]) - (u[1] - o[1]) * (v[0] - o[0])
    d1, d2, d3 = cross(p, a, b), cross(p, b, c), cross(p, c, a)
    neg = (d1 < 0) or (d2 < 0) or (d3 < 0)
    pos = (d1 > 0) or (d2 > 0) or (d3 > 0)
    return not (neg and pos)


def freeze_frame_features(loc, frame):
    out = dict(has_freeze_frame=frame is not None, n_opp_cone=np.nan, gk_x=np.nan,
               gk_y=np.nan, gk_dist=np.nan, nearest_opp_dist=np.nan, n_opp_5yd=np.nan)
    if not frame:
        return out
    shot = np.array(loc, float)
    opp = [f for f in frame if not f["teammate"]]
    gk = [f for f in opp if name_of(f.get("position")) == "Goalkeeper"]
    field = [np.array(f["location"], float) for f in opp
             if name_of(f.get("position")) != "Goalkeeper"]
    out["n_opp_cone"] = sum(in_triangle(np.array(f["location"], float), shot, POST_L, POST_R)
                            for f in opp if name_of(f.get("position")) != "Goalkeeper")
    if gk:
        g = np.array(gk[0]["location"], float)
        out.update(gk_x=g[0], gk_y=g[1], gk_dist=float(np.linalg.norm(g - shot)))
    if field:
        d = np.linalg.norm(np.vstack(field) - shot, axis=1)
        out.update(nearest_opp_dist=float(d.min()), n_opp_5yd=int((d <= 5).sum()))
    return out


def mmss(s):
    m, sec = s.split(":")
    return int(m) + int(sec) / 60


def player_minutes(lineups, match_end):
    """Minutes and per-position minutes from the lineups' position spells."""
    mins, pos_mins, names, teams = defaultdict(float), defaultdict(float), {}, {}
    for team in lineups:
        for p in team["lineup"]:
            names[p["player_id"]] = p.get("player_nickname") or p["player_name"]
            teams[p["player_id"]] = team["team_name"]
            for s in p["positions"]:
                if s.get("from_period", 1) > 4:
                    continue
                start = mmss(s["from"])
                end = mmss(s["to"]) if s.get("to") else match_end
                end = min(end, match_end)
                mins[p["player_id"]] += max(end - start, 0)
                pos_mins[(p["player_id"], s["position"])] += max(end - start, 0)
    return mins, pos_mins, names, teams


def action_counts(events):
    """Per-player counts of on-ball and defensive actions in one match."""
    c = defaultdict(lambda: defaultdict(float))
    for e in events:
        if "player" not in e or e.get("period", 1) > 4:
            continue
        pid, t, loc = e["player"]["id"], e["type"]["name"], e.get("location")
        k = c[pid]
        if loc and t in ("Pass", "Carry", "Ball Receipt*", "Shot", "Dribble"):
            k["n_loc"] += 1
            k["sum_x"] += loc[0]
            k["sum_width"] += abs(loc[1] - 40)
        if t == "Pass":
            p = e["pass"]
            if p.get("aerial_won"):
                k["aerials_won"] += 1
            if name_of(p.get("type")) in SET_PIECE_PASSES:
                continue
            ok = "outcome" not in p
            k["passes"] += 1
            k["passes_completed"] += ok
            k["long_passes"] += p.get("length", 0) >= 32
            k["crosses"] += bool(p.get("cross"))
            k["through_balls"] += bool(p.get("through_ball")) or name_of(p.get("technique")) == "Through Ball"
            k["key_passes"] += bool(p.get("shot_assist") or p.get("goal_assist"))
            k["prog_passes"] += ok and (p["end_location"][0] - loc[0] >= 10)
        elif t == "Carry":
            k["carries"] += 1
            k["prog_carries"] += e["carry"]["end_location"][0] - loc[0] >= 10
        elif t == "Ball Receipt*":
            if "ball_receipt" not in e and loc[0] >= 102 and 18 <= loc[1] <= 62:
                k["box_receptions"] += 1
        elif t == "Dribble":
            k["dribbles"] += 1
            k["dribbles_completed"] += name_of(e["dribble"].get("outcome")) == "Complete"
        elif t == "Shot":
            s = e["shot"]
            if s.get("aerial_won"):
                k["aerials_won"] += 1
            if name_of(s.get("type")) != "Penalty":
                k["shots"] += 1
                k["npxg"] += s.get("statsbomb_xg", 0)
        elif t == "Duel":
            dt = name_of(e["duel"].get("type"))
            k["tackles"] += dt == "Tackle"
            k["aerials_lost"] += dt == "Aerial Lost"
        elif t == "Clearance":
            k["clearances"] += 1
            k["aerials_won"] += bool(e.get("clearance", {}).get("aerial_won"))
        elif t in ("Interception", "Block", "Pressure", "Dispossessed", "Miscontrol"):
            k[t.lower().replace(" ", "_") + "s"] += 1
        elif t == "Ball Recovery":
            k["recoveries"] += "ball_recovery" not in e or not e["ball_recovery"].get("recovery_failure")
        elif t == "Foul Committed":
            k["fouls"] += 1
    return c


def process_match(job):
    match, label, gender, want_profiles = job
    mid = match["match_id"]
    events = get_json(f"{BASE}events/{mid}.json")
    shots = []
    for e in events:
        if e["type"]["name"] != "Shot" or e["period"] > 4:
            continue
        s = e["shot"]
        end = s.get("end_location", [np.nan, np.nan, np.nan])
        row = dict(
            match_id=mid, competition=label, gender=gender,
            team=e["team"]["name"], player_id=e["player"]["id"], player=e["player"]["name"],
            period=e["period"], minute=e["minute"], second=e["second"],
            x=e["location"][0], y=e["location"][1],
            end_x=end[0], end_y=end[1], end_z=end[2] if len(end) > 2 else np.nan,
            body_part=name_of(s.get("body_part")), technique=name_of(s.get("technique")),
            shot_type=name_of(s.get("type")), play_pattern=name_of(e.get("play_pattern")),
            under_pressure=bool(e.get("under_pressure")), first_time=bool(s.get("first_time")),
            one_on_one=bool(s.get("one_on_one")), open_goal=bool(s.get("open_goal")),
            outcome=name_of(s.get("outcome")), sb_xg=s.get("statsbomb_xg"),
        )
        row["goal"] = int(row["outcome"] == "Goal")
        row.update(freeze_frame_features(e["location"], s.get("freeze_frame")))
        shots.append(row)

    profile = None
    if want_profiles:
        lineups = get_json(f"{BASE}lineups/{mid}.json")
        match_end = max(e["minute"] + e["second"] / 60 for e in events if e["period"] <= 4)
        mins, pos_mins, names, teams = player_minutes(lineups, match_end)
        profile = (mins, pos_mins, names, teams, action_counts(events))
    return shots, profile


def main():
    t0 = time.time()
    OUT.mkdir(exist_ok=True)
    comps = pd.DataFrame(get_json(BASE + "competitions.json"))
    jobs = []
    for cid, sid in COMPETITIONS:
        row = comps[(comps.competition_id == cid) & (comps.season_id == sid)].iloc[0]
        label = f"{row.competition_name} {row.season_name}"
        for m in get_json(f"{BASE}matches/{cid}/{sid}.json"):
            jobs.append((m, label, row.competition_gender, (cid, sid) == PROFILE_COMPETITION))
    print(f"{len(jobs)} matches to download")

    with ThreadPoolExecutor(max_workers=16) as pool:
        results = list(pool.map(process_match, jobs))
    print(f"downloaded and parsed in {time.time() - t0:.0f} s")

    # --- shots -------------------------------------------------------------
    shots = pd.DataFrame([r for s, _ in results for r in s])
    for col in ["competition", "gender", "team", "body_part", "technique", "shot_type",
                "play_pattern", "outcome"]:
        shots[col] = shots[col].astype("category")
    for col in ["x", "y", "end_x", "end_y", "end_z", "sb_xg", "gk_x", "gk_y", "gk_dist",
                "nearest_opp_dist"]:
        shots[col] = shots[col].astype("float32")
    shots.to_parquet(OUT / "lab06_shots.parquet", index=False)
    print(f"shots: {len(shots):,} rows from {shots.match_id.nunique()} matches")

    # --- player profiles (Premier League 2015/16) --------------------------
    mins, pos_mins = defaultdict(float), defaultdict(float)
    counts = defaultdict(lambda: defaultdict(float))
    names, teams_min = {}, defaultdict(float)
    for _, prof in results:
        if prof is None:
            continue
        m, pm, nm, tm, ac = prof
        for pid, v in m.items():
            mins[pid] += v
            teams_min[(pid, tm[pid])] += v
        for key, v in pm.items():
            pos_mins[key] += v
        names.update(nm)
        for pid, d in ac.items():
            for k, v in d.items():
                counts[pid][k] += v

    prim_pos = (pd.Series(pos_mins).rename_axis(["player_id", "position"]).reset_index(name="m")
                .sort_values("m").groupby("player_id").tail(1).set_index("player_id").position)
    prim_team = (pd.Series(teams_min).rename_axis(["player_id", "team"]).reset_index(name="m")
                 .sort_values("m").groupby("player_id").tail(1).set_index("player_id").team)
    prof = pd.DataFrame(counts).T.fillna(0)
    prof.index.name = "player_id"
    prof["minutes"] = pd.Series(mins)
    prof = prof[prof.minutes >= MIN_MINUTES].copy()
    prof["player"] = pd.Series(names)
    prof["team"] = prim_team
    prof["position"] = prim_pos
    prof = prof[prof.position != "Goalkeeper"]

    p90 = ["passes", "long_passes", "crosses", "through_balls", "key_passes", "prog_passes",
           "carries", "prog_carries", "dribbles", "shots", "npxg", "box_receptions",
           "tackles", "interceptions", "recoveries", "clearances", "blocks", "pressures",
           "aerials_won", "fouls", "dispossesseds", "miscontrols"]
    out = prof[["player", "team", "position", "minutes"]].copy()
    for col in p90:
        name = {"dispossesseds": "dispossessed"}.get(col, col)
        out[f"{name}_p90"] = prof[col] / prof.minutes * 90
    out["pass_completion"] = prof.passes_completed / prof.passes.clip(lower=1)
    out["dribble_success"] = prof.dribbles_completed / prof.dribbles.clip(lower=1)
    out["aerial_win_rate"] = prof.aerials_won / (prof.aerials_won + prof.aerials_lost).clip(lower=1)
    out["avg_x"] = prof.sum_x / prof.n_loc
    out["avg_width"] = prof.sum_width / prof.n_loc
    out["minutes"] = out.minutes.round(0).astype(int)
    out = out.reset_index().sort_values(["team", "player"]).round(4)
    out.to_csv(OUT / "lab06_player_profiles.csv", index=False)
    print(f"player profiles: {len(out)} outfield players with >= {MIN_MINUTES} minutes")
    print(f"total time {time.time() - t0:.0f} s")


if __name__ == "__main__":
    main()
