# IA1 — Data-driven scouting report

**Sports Analytics · MBDS · Individual assignment 1 of 3**

| | |
|---|---|
| Weight | 10% of the final grade (individual work totals 30%: scouting 10%, league simulation 10%, open project 10%) |
| Mode | Individual |
| Covers | Sessions 2–5: data collection, wrangling and integration, exploratory analysis, visualization (Labs 02–05) |
| Due | After Session 5. The exact deadline is on the course page |
| Expected effort | 10–12 hours |

## 1. The decision

International tournaments are a shop window. Players who perform well in a World Cup or a continental championship attract offers from clubs that never watched them before. Scouting departments cannot watch every match of every tournament, so they use event data to decide **which players are worth a scout's time**.

The Head of Recruitment of a club asks you:

> **From this tournament, which three players in this position should our scouts study first, and how much can we trust the numbers behind that list?**

She is not a data scientist. She knows that a few matches are a small sample, that a player's numbers depend on his or her team's style, and that a shortlist built on noise wastes scouting time. Your job is to build the shortlist from the event data, to be honest about its uncertainty, and to explain it in a one-page memo.

## 2. Your tournament and position

The **last digit of your IE student number** gives your tournament and the position you scout.

| Last digit | Tournament | StatsBomb `competition_id` / `season_id` | Position to scout |
|---|---|---|---|
| 0 | FIFA World Cup 2022 (men) | 43 / 106 | Striker |
| 1 | FIFA World Cup 2018 (men) | 43 / 3 | Winger / attacking midfielder |
| 2 | UEFA Euro 2020 (men) | 55 / 43 | Full-back / wing-back |
| 3 | Copa América 2024 (men) | 223 / 282 | Central / defensive midfielder |
| 4 | Africa Cup of Nations 2023 (men) | 1267 / 107 | Centre-back |
| 5 | FIFA Women's World Cup 2023 | 72 / 107 | Striker |
| 6 | FIFA Women's World Cup 2019 | 72 / 30 | Full-back / wing-back |
| 7 | UEFA Women's Euro 2025 | 53 / 315 | Central / defensive midfielder |
| 8 | UEFA Women's Euro 2022 | 53 / 106 | Centre-back |
| 9 | FIFA Women's World Cup 2023 | 72 / 107 | Winger / attacking midfielder |

Euro 2024 (men) is not in the table because Lab 03 used it.

**Positions.** StatsBomb records a position for every spell a player spends on the pitch. Map them to the five scouting positions with this table, and assign each player to the position where he or she played the most minutes in the tournament.

| Scouting position | StatsBomb position names |
|---|---|
| Centre-back | Center Back, Left Center Back, Right Center Back |
| Full-back / wing-back | Left Back, Right Back, Left Wing Back, Right Wing Back |
| Central / defensive midfielder | Left/Center/Right Defensive Midfield, Left/Center/Right Center Midfield, Center Midfield |
| Winger / attacking midfielder | Left Wing, Right Wing, Left Midfield, Right Midfield, Left/Center/Right Attacking Midfield |
| Striker | Striker, Center Forward, Left Center Forward, Right Center Forward, Secondary Striker |

Every variant has at least 35 players in the position with 180 minutes or more, so a shortlist is possible in every case. Smaller tournaments (31–32 matches) have smaller pools: take that into account when you choose a minimum.

## 3. Data

StatsBomb open data, free for research and education under the StatsBomb public data user agreement. **Credit StatsBomb as the data source** in your notebook and memo. Download the raw JSON (as in Labs 02 and 03), in parallel:

```python
import requests, pandas as pd
SB = "https://raw.githubusercontent.com/statsbomb/open-data/master/data"
matches = pd.json_normalize(requests.get(f"{SB}/matches/43/106.json", timeout=60).json(), sep="_")
events  = requests.get(f"{SB}/events/{matches.match_id[0]}.json", timeout=60).json()     # list of event dicts
lineups = requests.get(f"{SB}/lineups/{matches.match_id[0]}.json", timeout=60).json()    # two teams, players, position spells
```

`statsbombpy` (`sb.events(match_id)`, `sb.lineups(match_id)`) also works; silence its warning with `warnings.filterwarnings("ignore", message="credentials were not supplied")`. The starter notebook downloads the events and lineups of every match of your tournament (about 5–30 seconds) and flattens the events into one table.

Facts you will need: the pitch is 120 × 80 yards and every event is recorded with the acting team attacking towards x = 120; the penalty box is x ≥ 102 and 18 ≤ y ≤ 62; period 5 is a penalty shoot-out, which is not playing time; StatsBomb's `shot_statsbomb_xg` is the xG of a shot.

## 4. Tasks

Number your notebook sections like the tasks.

1. **Collect.** Download the events and lineups of every match in your tournament. Check that you have every match, no duplicated event ids, and sensible ranges.
2. **Minutes and positions.** Compute minutes played per player from the lineups (Lab 03 shows one way; handle extra time, shoot-outs and substitutions) and each player's scouting position. Check your minutes: a team's player-minutes in a match should be close to 11 × the match length.
3. **Per-90 profile.** Choose **6 to 8 metrics** for your position and justify each one in a sentence from the recruiter's point of view (what does it tell her about the role?). Define each one precisely (which events, which filters). At least one must measure quality or efficiency rather than volume (a success percentage, an xG-based metric, or a possession-adjusted metric). Compute them per 90 minutes.
4. **Small samples.** Choose a minimum number of minutes and justify it with evidence from your data (for example a funnel plot and the size of the pool it leaves). Then go further than a threshold: attach uncertainty to each player's numbers with a bootstrap over matches (the default route, using the bootstrap taught in Lab 04). Resample whole matches, recompute minutes and metrics, and report intervals and ranking changes. Alternatively, shrink rates towards the position average with a justified empirical-Bayes method; this is an optional extension previewing Lab 07, not a prerequisite before the Session 5 deadline. Show how much your ranking changes because of it.
5. **Shortlist.** Rank the players with a transparent method (for example the average percentile across your metrics, with weights you justify) and choose three. Test how robust the list is: does it survive a different threshold, different weights, or resampling of matches?
6. **Charts.** One percentile radar or pizza chart per shortlisted player with `mplsoccer` (`Radar` or `PyPizza`), with the comparison pool stated on the chart. Plus **one comparison chart of your choice** that shows the three against the rest of the pool. Every chart has a title, labelled axes or parameters with units, and a source note.
7. **Data-quality log.** List at least three data-quality issues you found in *your* tournament's data, with how many records each affected and what you did about it.
8. **Memo** (PDF, at most 600 words, at most two charts). To the Head of Recruitment: the three players in order, the evidence for each, the main risks (sample size, team style and opponents, tournament context), what event data cannot tell her (for example age, fitness, contract, cost, character), and the next step for the scouts. End with a short paragraph **"What would change my recommendation"**.
9. **Reflection** (notebook, at most 150 words). Which one of your choices (threshold, metrics, weights, shrinkage) changes the shortlist the most? Show it with a number from your notebook.

**You may** add data from other sources (for example Transfermarkt ages or market values, as in Lab 03) if it helps the decision; say how you matched the players. It is not required.

## 5. Deliverables and format

Upload to the course page:

- `IA1_<Surname>_<Name>.ipynb`: runs top to bottom on a fresh kernel (Colab or local) with no errors and no manual steps, in less than 5 minutes.
- `IA1_<Surname>_<Name>.html`: the executed notebook exported to HTML.
- `IA1_<Surname>_<Name>_memo.pdf`: the memo (Task 8), at most 600 words plus two charts.

At the top of the notebook write your student number and the tournament and position it gives you. Every number in your memo must be printed in your executed notebook. Put the AI-use statement (Section 7) at the end of the notebook.

## 6. Rubric (100 points)

| Criterion | Points | Excellent (90–100%) | Good (70–89%) | Satisfactory (50–69%) | Insufficient (< 50%) |
|---|---|---|---|---|---|
| 1–2. Collection, minutes and positions | 15 | All matches; checks pass; minutes correct incl. extra time and shoot-outs; positions by most minutes; validated against 11 × match length | Correct with minor gaps in checks | Minutes approximated (e.g. 90 per appearance) or positions from the first spell only | Data incomplete or minutes wrong |
| 3. Metric choice and per-90 profile | 15 | 6–8 well-defined metrics, each justified for the role; at least one quality/efficiency metric; set pieces, penalties and shoot-outs handled | Good set, some definitions vague | Generic metrics not tied to the role | Fewer than 6 metrics or wrong computation |
| 4. Small samples | 15 | Threshold justified with evidence; shrinkage or uncertainty implemented correctly; effect on the ranking shown | Threshold justified; shrinkage or uncertainty attempted with minor errors | Threshold only, without evidence | Small samples ignored |
| 5. Shortlist and robustness | 15 | Transparent ranking; weights justified; robustness tested in at least two ways and discussed | Ranking clear; one robustness check | Ranking without robustness | No clear method |
| 6. Charts | 15 | Three correct pizza/radar charts with pool stated, plus an informative comparison chart; clean labels, units and sources | Charts correct, minor labelling issues | Charts present but hard to read or misleading (e.g. raw values on a percentile scale) | Charts missing or wrong |
| 7. Data-quality log | 10 | ≥ 3 real issues with counts and handling | 3 issues, limited evidence | 1–2 issues | None |
| 8–9. Memo and reflection | 15 | Decision-focused, plain language, risks and limits of event data explicit; specific "what would change my recommendation"; reflection quantified | Clear; some risks or limits missing | Mostly describes methods | Missing, over the limit, or claims not supported by the notebook |

**Deductions.** Notebook does not run top to bottom: −10. Word limit exceeded: −5 for every started 10% over. Wrong variant (tournament or position not the one your student number gives): the submission is capped at 50 points.

**Late submissions.** −10 points for each started day late, up to 3 days; after 3 days the submission is not graded (0), unless an extension was approved in advance by the programme office.

## 7. Use of generative AI

The course encourages critical use of GenAI tools (syllabus AI policy): you may use them to write or debug code, to look up methods, or to improve your English. You are responsible for every number and claim: check them against your own outputs. Acknowledging AI use does not lower your grade; not acknowledging it is a breach of IE's academic-honesty rules. End the notebook with one of these statements:

> I acknowledge the use of [AI system and link] to [specify how you used it]. The prompts used include [list of prompts]. The output of these prompts was used to [explain how you used the outputs in your work].

> No content generated by AI technologies has been used in this assignment.

A submission without a statement is incomplete: you will be asked to add it within 24 hours, otherwise 5 points are deducted.

The assignment is designed so that a generic AI answer is not enough: each student has a different tournament and position, the data-quality log and the memo must quote numbers from your own outputs, and the reflection asks which of your own choices matters most.

---
**Sources and licences.** Event and lineup data: [StatsBomb open data](https://github.com/statsbomb/open-data), used under the StatsBomb public data user agreement; credit StatsBomb as the data source. Charts: [mplsoccer](https://mplsoccer.readthedocs.io) (MIT licence).
