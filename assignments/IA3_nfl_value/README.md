# IA3 — Value for money in the NFL

**Sports Analytics · MBDS · Individual assignment 3 of 3**

| | |
|---|---|
| Weight | 8% of the final grade (individual work totals 25%: IA1 8%, IA2 9%, IA3 8%) |
| Mode | Individual |
| Covers | Sessions 3, 11 and 12: data integration, the business of sport, modern data (Labs 03, 11, 12) |
| Due | After Session 12. The exact deadline is on the course page |
| Expected effort | 10–12 hours |

## 1. The decision

The NFL has a hard salary cap: every team can spend the same maximum on player salaries, so a front office wins by buying performance cheaply. A contract's **APY** (average per year) divided by the cap of the year it was signed (`apy_cap_pct`) is the usual way to compare prices across years.

It is March of year **D**, just before free agency. The General Manager has set aside money for one position group and asks you:

> **Which three players at this position should we try to sign or trade for, because they are likely to deliver more than they cost, and how confident are we?**

The GM knows that last season's numbers flatter some players and hide others, that players age, and that a cheap rookie contract is not available to buy. You will join contracts to performance, build a metric the data can support, separate skill from noise, model performance against pay, and recommend three targets within the budget. Because the season after the decision is already in the data, you will also check how your recommendation would have turned out.

**No hindsight.** Everything up to and including the memo must use only seasons up to D−1 and contracts signed up to D−1. Season D and contracts signed in D are used **only** in the backtest (Task 7).

## 2. Your position group and decision year

The **last digit of your IE student number** gives your variant. The performance window is the three seasons before the decision.

| Last digit | Position group | Decision (March of) | Performance window | Backtest season | Budget per target (APY, % of cap) |
|---|---|---|---|---|---|
| 0 | Quarterbacks (QB) | 2025 | 2022–2024 | 2025 | 6.0 |
| 1 | Running backs (RB) | 2025 | 2022–2024 | 2025 | 2.5 |
| 2 | Wide receivers (WR) | 2025 | 2022–2024 | 2025 | 5.0 |
| 3 | Tight ends (TE) | 2025 | 2022–2024 | 2025 | 3.0 |
| 4 | Edge rushers (ED) | 2025 | 2022–2024 | 2025 | 6.0 |
| 5 | Quarterbacks (QB) | 2024 | 2021–2023 | 2024 | 6.0 |
| 6 | Running backs (RB) | 2024 | 2021–2023 | 2024 | 2.5 |
| 7 | Wide receivers (WR) | 2024 | 2021–2023 | 2024 | 5.0 |
| 8 | Tight ends (TE) | 2024 | 2021–2023 | 2024 | 3.0 |
| 9 | Edge rushers (ED) | 2024 | 2021–2023 | 2024 | 6.0 |

The budget is the most the club will pay **per target**. The three targets are ranked alternatives, not a package. A QB budget of 6% of the cap rules out the highest-paid starters, whose APY is around 20% of the cap or more: the GM wants value, not a star. Every variant has at least 12 veteran players with recent playing time inside the budget.

Use the position in the contracts table (`position`, OverTheCap's classification; edge rushers are `ED`) to decide who belongs to your group.

## 3. Data

Start with the [15-minute Lab 11 contracts practice](../../labs/lab11-contracts-ia3-practice.md) to rehearse the player-ID join, decision-date cutoff and cap-share calculation.

All from [nflverse](https://github.com/nflverse) through `nflreadpy` (licence CC-BY 4.0; credit nflverse). Contracts were compiled by OverTheCap; advanced defensive statistics and snap counts come from Pro Football Reference. `nflreadpy` returns polars data frames: call `.to_pandas()`.

```python
import nflreadpy as nfl
seasons = list(range(2015, 2026))
contracts = nfl.load_contracts().to_pandas()                                  # one row per contract
stats     = nfl.load_player_stats(seasons, summary_level="reg").to_pandas()  # one row per player-season
teams     = nfl.load_team_stats(seasons, summary_level="reg").to_pandas()    # one row per team-season
players   = nfl.load_players().to_pandas()                                   # ids (gsis_id, pfr_id), birth_date
# edge rushers only:
pfr_def   = nfl.load_pfr_advstats(list(range(2018, 2026)), stat_type="def", summary_level="season").to_pandas()  # pressures: prss
snaps     = nfl.load_snap_counts(list(range(2018, 2026))).to_pandas()        # defense_snaps per game, pfr_player_id
```

Key facts:

- `contracts.gsis_id` is the NFL player id; it equals `stats.player_id`. `players` links `gsis_id` to `pfr_id` (Pro Football Reference) for the edge-rusher data.
- `apy_cap_pct` is APY divided by the cap of the signing year (0.05 = 5%). `year_signed`, `years`, `draft_year`, `draft_team` describe the contract; a contract signed in the player's draft year is a rookie contract, priced by the collective bargaining agreement's wage scale. `season_history` has each season's cap charge.
- Play-by-play (`nfl.load_pbp`) is allowed if you need it, but it is about 50 MB per season: load few seasons and select columns.
- The 2026 season is in progress and is not part of this assignment.

**Do not use the injury reports (`load_injuries`) for named players.** Injury and health information about individuals is outside the scope of this course's data-governance rules; if you discuss injury risk, do it in general terms or with aggregated data.

## 4. Tasks

Number your notebook sections like the tasks.

1. **Integrate contracts and performance.** Join the two sources and document the join: which key, the match rate in both directions (how many player-seasons find a contract, and how many contracts at your position find performance data), what does not match and why. Show one concrete example of why joining on names is unsafe. Define the **contract in force at the decision date** and flag rookie contracts and contracts that expire after season D−1. State the limitations of your definition.
2. **Performance metric.** Choose a metric for your position that the public data support, and justify it in two or three sentences for the GM. Suggestions (you may choose another if you defend it): QB, EPA per dropback (passing EPA / (attempts + sacks)); RB, EPA per opportunity (carries + targets); WR and TE, receiving yards or EPA per team dropback (a proxy for yards per route run, which is not public); ED, pressures per defensive snap. Define a minimum volume for a "qualified" season.
3. **Stability, regression to the mean and age.** Measure how much of the metric carries over from one season to the next. Use it to shrink each player's window performance towards the position average (empirical Bayes, or the rule k = n̄(1−r)/r). Estimate an age effect (for example the delta method: change from one season to the next by age) and say what biases it.
4. **Value model.** Model expected performance from pay (for example, projected performance on log(cap %)), and/or the market price from performance and age. Treat rookie contracts separately and say why. Identify the players who deliver more than their pay predicts. One chart of performance against pay.
5. **Uncertainty.** Attach uncertainty to each candidate's projection (posterior standard deviation, bootstrap, or prediction interval) and to the value ranking. Report, for each target, a probability that matters to the GM (for example, the probability of being above the position median next season).
6. **Targets.** Recommend three targets (free agents or trade targets) that fit the budget. For each: projected performance with uncertainty, age, expected cost (current APY for a trade; your model's market price for a free agent), and the main risk.
7. **Backtest** (separate section, after the memo is final). Compare your projections with what happened in season D: is your projection more accurate than "last season's number" across all qualified players? How did your three targets perform? Did any of them sign a new contract in year D, and was the price close to your model's?
8. **Memo** (PDF, at most 600 words, at most two charts). To the GM, written as of March of year D (no hindsight): the three targets in order, why each is value for money, the cost against the budget, how sure you are, and the risks (age, regression, role and scheme, contract structure). End with a short paragraph **"What would change my recommendation"**.
9. **Reflection** (notebook, at most 150 words, after the backtest). Was your recommendation right for the right reasons? Which of your modelling choices would you change?

## 5. Deliverables and format

Upload to the course page:

- `IA3_<Surname>_<Name>.ipynb`: runs top to bottom on a fresh kernel (Colab or local) with no errors and no manual steps, in less than 5 minutes.
- `IA3_<Surname>_<Name>.html`: the executed notebook exported to HTML.
- `IA3_<Surname>_<Name>_memo.pdf`: the memo (Task 8), at most 600 words plus two charts.

At the top of the notebook write your student number, the position group, decision year and budget it gives you, and the date you downloaded the data (nflverse updates daily). Every number in your memo must be printed in your executed notebook. Put the AI-use statement (Section 7) at the end of the notebook.

## 6. Rubric (100 points)

| Criterion | Points | Excellent (90–100%) | Good (70–89%) | Satisfactory (50–69%) | Insufficient (< 50%) |
|---|---|---|---|---|---|
| 1. Integration | 15 | Join on ids; match rates in both directions; unmatched cases explained; name pitfall shown; contract in force, rookie and expiring flags defined with limitations | Join correct, match rate reported, some definitions loose | Join on names, or match rate missing | Join wrong or undocumented |
| 2. Performance metric | 10 | Metric suited to the position, supported by the data, justified for the GM; qualification rule justified | Reasonable metric, thin justification | Generic metric (e.g. raw yards) without adjustment for opportunity | Metric not computable or meaningless |
| 3. Stability, shrinkage, age | 15 | Year-to-year stability measured; shrinkage implemented correctly; age effect estimated and its biases discussed | Shrinkage correct, age treated qualitatively | Only a minimum-volume filter | Small samples and age ignored |
| 4. Value model | 20 | Sound model of performance vs pay (or price vs performance), rookie contracts handled, residuals interpreted, informative chart | Model correct, interpretation thin | Ranking by performance per dollar without a model | No value analysis |
| 5. Uncertainty | 10 | Intervals or probabilities for each candidate and for the ranking, interpreted for the GM | Uncertainty for projections only | Mentioned, not quantified | Absent |
| 6. Targets | 10 | Three targets within budget, cost assumptions explicit, risks specific, no hindsight | Targets sensible, one element missing | Targets outside the budget or not justified | Missing |
| 7. Backtest | 5 | Projection vs naive compared; targets' outcomes and new contracts checked | Partial | Anecdotal | Missing |
| 8–9. Memo and reflection | 15 | Decision-focused, plain language, honest uncertainty, specific "what would change my recommendation"; reflection candid | Clear, some gaps | Mostly method description | Missing, over the limit, or uses season-D information |

**Deductions.** Notebook does not run top to bottom: −10. Word limit exceeded: −5 for every started 10% over. Wrong variant (position or decision year not the one your student number gives): the submission is capped at 50 points. Season-D information used in Tasks 1–6 or the memo: Criteria 6 and 8–9 are capped at 50%. Named-player injury data: −10.

**Late submissions.** −10 points for each started day late, up to 3 days; after 3 days the submission is not graded (0), unless an extension was approved in advance by the programme office.

## 7. Use of generative AI

The course encourages critical use of GenAI tools (syllabus AI policy): you may use them to write or debug code, to look up methods, or to improve your English. You are responsible for every number and claim: check them against your own outputs. Acknowledging AI use does not lower your grade; not acknowledging it is a breach of IE's academic-honesty rules. End the notebook with one of these statements:

> I acknowledge the use of [AI system and link] to [specify how you used it]. The prompts used include [list of prompts]. The output of these prompts was used to [explain how you used the outputs in your work].

> No content generated by AI technologies has been used in this assignment.

A submission without a statement is incomplete: you will be asked to add it within 24 hours, otherwise 5 points are deducted.

The assignment is designed so that a generic AI answer is not enough: each student has a different position, decision year and budget, the memo must quote numbers from your own outputs, and the backtest and reflection ask you to judge your own recommendation against what happened.

---
**Sources and licences.** NFL player statistics, team statistics, players, snap counts and contracts: [nflverse](https://github.com/nflverse) (CC-BY 4.0); credit nflverse. Contracts originally compiled by [OverTheCap](https://overthecap.com); advanced statistics and snap counts originally from [Pro Football Reference](https://www.pro-football-reference.com).
