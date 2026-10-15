"""Build team-match pressing and possession metrics for UEFA Euro 2024 (Lab 08).

Source
------
StatsBomb open data (https://github.com/statsbomb/open-data), competition 55
(UEFA Euro), season 282 (2024): all 51 matches. The raw event JSON for every
match is fetched in parallel from GitHub (about 140 MB in total, never saved).

What it keeps
-------------
One row per team per match (102 rows) with:

* match_id, match_date, stage, team, opponent, goals_for, goals_against
* opp_passes_own60   passes by the opponent in its own defensive 60% of the
                     pitch (x < 72 in the opponent's 120 x 80 frame)
* def_actions_opp60  defensive actions by the team in the same zone, i.e. in
                     its own attacking 60% (x > 48 in the team's frame):
                     tackles (Duel of type "Tackle"), interceptions,
                     non-offensive fouls committed, and "Dribbled Past"
                     events (failed challenges)
* ppda               opp_passes_own60 / def_actions_opp60
* passes, pass_share team passes and its share of all passes in the match
                     (a simple proxy for possession)
* possessions, passes_per_possession
                     StatsBomb possession sequences owned by the team and the
                     mean number of passes in them (possession-chain length)

Output: data/lab08_euro2024_team_match.csv (about 15 kB).
Runtime: 10-90 s depending on the connection.

Run from the repository root or from prep/:  python prep/lab08_euro2024_pressing.py
"""
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import pandas as pd
import requests

RAW = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
COMP, SEASON = 55, 282
OUT = Path(__file__).resolve().parent.parent / "data" / "lab08_euro2024_team_match.csv"


def get_json(url):
    r = requests.get(url, timeout=60)
    r.raise_for_status()
    return r.json()


def is_defensive_action(e):
    t = e["type"]["name"]
    if t == "Duel":
        return e.get("duel", {}).get("type", {}).get("name") == "Tackle"
    if t == "Foul Committed":
        return not e.get("foul_committed", {}).get("offensive", False)
    return t in ("Interception", "Dribbled Past")


def team_rows(match, events):
    teams = [match["home_team"]["home_team_name"], match["away_team"]["away_team_name"]]
    goals = {teams[0]: match["home_score"], teams[1]: match["away_score"]}
    rows = []
    for team in teams:
        opp = teams[1] if team == teams[0] else teams[0]
        mine = [e for e in events if e.get("team", {}).get("name") == team]
        theirs = [e for e in events if e.get("team", {}).get("name") == opp]
        passes = [e for e in mine if e["type"]["name"] == "Pass"]
        opp_passes = [e for e in theirs if e["type"]["name"] == "Pass"]
        opp_own60 = sum(e["location"][0] < 72 for e in opp_passes)
        def_act = sum(is_defensive_action(e) and e["location"][0] > 48
                      for e in mine if "location" in e)
        poss = {e["possession"] for e in events
                if e.get("possession_team", {}).get("name") == team}
        rows.append({
            "match_id": match["match_id"], "match_date": match["match_date"],
            "stage": match["competition_stage"]["name"], "team": team, "opponent": opp,
            "goals_for": goals[team], "goals_against": goals[opp],
            "opp_passes_own60": opp_own60, "def_actions_opp60": def_act,
            "ppda": opp_own60 / def_act if def_act else float("nan"),
            "passes": len(passes), "pass_share": len(passes) / (len(passes) + len(opp_passes)),
            "possessions": len(poss),
            "passes_per_possession": len(passes) / len(poss),
        })
    return rows


def main():
    matches = get_json(f"{RAW}/matches/{COMP}/{SEASON}.json")
    with ThreadPoolExecutor(max_workers=16) as pool:
        all_events = list(pool.map(
            lambda m: get_json(f"{RAW}/events/{m['match_id']}.json"), matches))
    rows = [r for m, ev in zip(matches, all_events) for r in team_rows(m, ev)]
    df = pd.DataFrame(rows).sort_values(["match_date", "match_id", "team"])
    assert len(df) == 2 * len(matches) and df.ppda.notna().all()
    OUT.parent.mkdir(exist_ok=True)
    df.round(4).to_csv(OUT, index=False)
    print(f"{len(matches)} matches -> {OUT} ({OUT.stat().st_size / 1e3:.1f} kB)")


if __name__ == "__main__":
    main()
