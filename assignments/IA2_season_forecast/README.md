# IA2 — Forecasting a league season

**Sports Analytics · MBDS · Individual assignment 2 of 3**

| | |
|---|---|
| Weight | 10% of the final grade (individual work totals 30%: scouting 10%, league simulation 10%, open project 10%) |
| Mode | Individual |
| Covers | Sessions 6–8: machine learning, outcome prediction, forecast evaluation (Labs 06–08) |
| Due | After Session 8. The exact deadline is on the course page |
| Expected effort | 10–12 hours |

## 1. The decision

It is mid-January. Your club has played half of its league season. The board meets before the January transfer window closes and must decide whether to release extra money for signings. They do not want adjectives ("we look safe", "we are in the race"). They want to know:

> **How likely are we to finish in the top 4 (or to be relegated), and how sure are we of that number?**

You are the club's analyst. You will build a team-strength model from the first half of the season, simulate the rest of the season at least 10,000 times, check how good your match forecasts are, and then compare your forecast with what really happened (the season is over in the data, so you can grade yourself). The board briefing must be written **as of the cut-off date**: it may only use information available on that day. The comparison with the final table is a separate section of your notebook.

**Relation to Lab 07.** Lab 07 fitted a Poisson model to the first half of the Premier League 2024/25 and scored its match forecasts. This assignment starts where Lab 07 stopped. Re-running Lab 07 earns very few points: marks are for what goes beyond it (a different league and season, a stronger model, the season simulation, the ranked probability score, uncertainty, the reality check and the briefing).

## 2. Your league, season and club

Use the digits of your IE student number. **Last digit** → league and season. **Second-to-last digit** → your club: the team in that position of the league table at the cut-off.

| Last digit | League (Transfermarkt `competition_id`) | Season (`season`) |
|---|---|---|
| 0 | Premier League (`GB1`) | 2025/26 (`2025`) |
| 1 | LaLiga (`ES1`) | 2025/26 (`2025`) |
| 2 | Serie A (`IT1`) | 2025/26 (`2025`) |
| 3 | Bundesliga (`L1`) | 2025/26 (`2025`) |
| 4 | Ligue 1 (`FR1`) | 2025/26 (`2025`) |
| 5 | Premier League (`GB1`) | 2023/24 (`2023`) |
| 6 | LaLiga (`ES1`) | 2024/25 (`2024`) |
| 7 | Serie A (`IT1`) | 2024/25 (`2024`) |
| 8 | Bundesliga (`L1`) | 2024/25 (`2024`) |
| 9 | Ligue 1 (`FR1`) | 2024/25 (`2024`) |

| Second-to-last digit | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---|---|---|---|---|---|---|---|---|---|
| Your club's position at the cut-off | 3rd | 4th | 5th | 6th | 7th | 6th from bottom | 5th from bottom | 4th from bottom | 3rd from bottom | 2nd from bottom |

"3rd from bottom" is 18th in a 20-team league and 16th in an 18-team league. Rank the table at the cut-off by points, then goal difference, then goals scored. The Premier League 2024/25 is not in the table because Lab 07 used it.

**Cut-off.** Half-way: matchday 19 in 20-team leagues, matchday 17 in the Bundesliga and Ligue 1 (18 teams). Define the cut-off as a **date** (the end of that matchday), not as "all matches with matchday ≤ 19". Some matches are postponed and played weeks later; a forecaster on the cut-off date did not know their results. Say how many such matches your league has.

**Zones.** Use these simplified zones in every league: *title* = 1st; *top 4* = positions 1–4 (a proxy for the Champions League places); *relegation* = the bottom three positions (in the Bundesliga and Ligue 1 this includes the relegation play-off place). Mention in your briefing how the real rules for your league differ.

## 3. Data

Transfermarkt datasets (GitHub: dcaribou), public release, licence CC0. One file has every match:

```python
import numpy as np, pandas as pd
TM = "https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data"
games = pd.read_csv(f"{TM}/games.csv.gz", storage_options={"User-Agent": "Mozilla/5.0"})  # without the header: HTTP 403
league = games[(games.competition_id == "L1") & (games.season == 2024)
               & (games.competition_type == "domestic_league")].copy()
league["matchday"] = league["round"].str.extract(r"(\d+)").astype(int)
league["date"] = pd.to_datetime(league.date)
```

Useful columns: `date`, `matchday` (parsed from `round`), `home_club_name`, `away_club_name`, `home_club_goals`, `away_club_goals`, and `home_club_position` / `away_club_position` (Transfermarkt's table position after that match). The same file has earlier seasons of every league (from 2012), which you may use for baselines, priors or time-weighting. The release is updated weekly: **check that your season is complete** (every club plays every other club home and away) and state the date you downloaded the data. Credit "Transfermarkt datasets (dcaribou), CC0".

The starter notebook `starter.ipynb` loads the data and sets your parameters from your student number.

## 4. Tasks

Number your notebook sections like the tasks.

1. **Data and cut-off.** Load your league-season, check completeness and duplicates, define the cut-off date, list postponed matches, and print the table at the cut-off. Identify your club.
2. **Baselines.** Build (a) the "outcome frequencies" forecast (every remaining match gets the home/draw/away shares of the first half), (b) one rating-based baseline, either Elo ratings (state K, home advantage and how promoted teams start) or a points-per-game model, and (c) a points-per-game projection of the final table (current points + current points per game × matches left).
3. **Team-strength model.** Fit a Poisson GLM with attack, defence and home advantage on the matches before the cut-off. Then add **at least one extension** and justify it: the Dixon–Coles correction for low scores, time-weighting that also uses the previous season (choose the weighting without looking at the second half, e.g. by tuning on the previous season), or another extension you can defend. Report and interpret home advantage and the strongest and weakest attacks and defences.
4. **Evaluate the match forecasts** of every model on all matches after the cut-off, with no updating: log loss, Brier score and **ranked probability score** (implement it yourself and explain in one sentence why it suits home/draw/away outcomes), plus a calibration plot. Are the differences between your best model and the baselines larger than noise? Use a paired bootstrap or another justified method.
5. **Simulate the rest of the season** at least 10,000 times with your preferred model. For every club report expected points, an 80% interval for final points, and P(title), P(top 4), P(relegation). Draw one chart of the distribution of final positions. Report the Monte Carlo error. Then add **parameter uncertainty** (for example, draw the model coefficients from their estimated sampling distribution, or bootstrap the first-half matches, for each simulated season) and show how your club's probabilities change.
6. **Reality check.** Compare the forecast with the final table: points error against the PPG projection, rank correlation, coverage of your 80% intervals (with and without parameter uncertainty), Brier score of the season-level probabilities. Explain the biggest miss. Check whether the table you compute from results matches the official order (`*_club_position` on the last matchday) and explain any difference.
7. **Board briefing** (PDF, at most 500 words, one chart allowed). Written as of the cut-off date for your club's board: the probability of the outcome that matters for your club, how sure you are and why (match randomness versus parameter uncertainty), how many points the club probably needs, and one recommendation. End with a short paragraph **"What would change our view"**: name the events or evidence (for example, results in the next five matches, an injury to a key player, a better model) that would change the recommendation, and by how much if you can quantify it.
8. **Reflection** (notebook, at most 150 words). Looking at Task 6, was your briefing right for the right reasons? What would you do differently next season?

## 5. Deliverables and format

Upload to the course page:

- `IA2_<Surname>_<Name>.ipynb`: runs top to bottom on a fresh kernel (Colab or local) with no errors and no manual steps, in less than 5 minutes. Fix random seeds.
- `IA2_<Surname>_<Name>.html`: the executed notebook exported to HTML.
- `IA2_<Surname>_<Name>_briefing.pdf`: the board briefing (Task 7), at most 500 words plus one chart.

At the top of the notebook, write your student number, the league, season and club it gives you, the cut-off date and the date you downloaded the data. Every number in your text must come from your executed notebook. Put the AI-use statement (Section 7) at the end of the notebook.

## 6. Rubric (100 points)

| Criterion | Points | Excellent (90–100%) | Good (70–89%) | Satisfactory (50–69%) | Insufficient (< 50%) |
|---|---|---|---|---|---|
| 1. Data and cut-off | 10 | Completeness and duplicates checked; cut-off defined by date; postponed matches identified; correct table and club | Correct data and club; cut-off by matchday with the issue acknowledged | Minor errors in the table or the club | Wrong league, season or club; no checks |
| 2. Baselines | 10 | Three baselines, clearly specified (Elo choices or PPG model justified); used consistently in Tasks 4 and 6 | Baselines correct, some choices unexplained | Only one or two baselines | No baseline, or baselines that use future data |
| 3. Team-strength model | 20 | Poisson GLM correct; extension implemented correctly and tuned without the test half; parameters interpreted | GLM correct; extension present with minor issues | Lab 07 model only, correctly applied to the new league | Model incorrect or not interpretable |
| 4. Forecast evaluation | 15 | Log loss, Brier and own RPS correct; calibration plot with uncertainty; differences tested against noise and discussed | All scores correct; limited discussion | Some scores missing or calibration plot unreadable | Scores wrong or evaluated on training data |
| 5. Simulation and uncertainty | 20 | ≥ 10,000 seasons, correct points and tie-breaks; all clubs' probabilities and intervals; Monte Carlo error; parameter uncertainty implemented and interpreted | Simulation correct; parameter uncertainty only discussed | Simulation with errors (e.g. fixtures missing, ties ignored) | No working simulation |
| 6. Reality check | 10 | All comparisons done; biggest miss explained; computed vs official table discussed | Most comparisons done | Only a visual comparison | Missing |
| 7–8. Briefing and reflection | 15 | Decision-focused, written as of the cut-off, probabilities with honest uncertainty, clear points target and recommendation; "what would change our view" specific; reflection candid | Clear but less specific about uncertainty or the recommendation | Mostly a description of methods | Missing, over the limit, or uses hindsight |

**Deductions.** Notebook does not run top to bottom: −10. Word limit exceeded: −5 for every started 10% over. Wrong variant (league, season or club not the one your student number gives): the submission is capped at 50 points. Hindsight in the briefing (using results after the cut-off): the briefing criterion is capped at 50%.

**Late submissions.** −10 points for each started day late, up to 3 days; after 3 days the submission is not graded (0), unless an extension was approved in advance by the programme office.

## 7. Use of generative AI

The course encourages critical use of GenAI tools (syllabus AI policy): you may use them to write or debug code, to look up methods, or to improve your English. You are responsible for every number and claim: check them against your own outputs. Acknowledging AI use does not lower your grade; not acknowledging it is a breach of IE's academic-honesty rules. End the notebook with one of these statements:

> I acknowledge the use of [AI system and link] to [specify how you used it]. The prompts used include [list of prompts]. The output of these prompts was used to [explain how you used the outputs in your work].

> No content generated by AI technologies has been used in this assignment.

A submission without a statement is incomplete: you will be asked to add it within 24 hours, otherwise 5 points are deducted.

The assignment is designed so that a generic AI answer is not enough: each student has a different league, season and club, the briefing must quote numbers from your own outputs, and Tasks 6–8 ask you to interpret what your own model got right and wrong.

---
**Sources and licences.** Match data: [dcaribou/transfermarkt-datasets](https://github.com/dcaribou/transfermarkt-datasets) (CC0), scraped from Transfermarkt. Methods: Dixon, M. J. and Coles, S. G. (1997), *Modelling association football scores and inefficiencies in the football betting market*, Journal of the Royal Statistical Society C 46(2); Constantinou, A. C. and Fenton, N. E. (2012), *Solving the problem of inadequate scoring rules for assessing probabilistic football forecast models*, Journal of Quantitative Analysis in Sports 8(1).
