# Final group project — Decision analytics for a sports organisation

**Sports Analytics · MBDS · IE University**

| | |
|---|---|
| Weight | **Group work 20%** (proposal + progress check + repository and decision report) and **group presentation 20%** |
| Mode | Groups of 3–5 students. Individual marks are adjusted by an anonymous peer evaluation (up to ±15%, Section 8) |
| Milestones | Proposal after **Session 6** · progress check after **Session 11** · final submission and presentation in **Session 15** |
| Expected effort | About 40 hours per student over the second half of the course |
| Files in this folder | `README.md` (this brief), `starter.ipynb` (how to load the data of every option), `templates/` (proposal, report outline, repository README, contribution statement, meeting log, AI-use statement, peer-evaluation form) |

## 1. What you will do

Your group works as the analytics team of a real type of sports organisation. A named stakeholder (a sporting director, a head coach, a medical department, a commercial director…) has a decision to make. You choose one of the options below, frame the decision, build the analysis on real public data, and deliver:

1. a **repository** that someone else can run from top to bottom;
2. a **decision report** (≤ 2,500 words) that tells the stakeholder what to do, how sure you are, and what would change your mind;
3. a **10-minute presentation** in Session 15, followed by 5 minutes of questions that any member may be asked to answer.

This is a business-analytics master: a technically perfect model that does not answer the stakeholder's question scores poorly, and so does a confident recommendation that the evidence does not support.

## 2. Choosing an option

- Each group chooses **one option (1–8)** and a **focus** that makes the project its own: the club, team, player, position, league or season named in the option.
- **No two groups may have the same option and focus.** At most two groups per option. Options are allocated first come, first served through the sign-up sheet on the course page; the proposal confirms the choice.
- Option 8 (open) needs the instructor's written approval before the proposal deadline.

## 3. The options

All data sources below were tested from Python in October 2026. The `starter.ipynb` notebook in this folder loads each of them. Labs referred to are the course labs in `labs/`; your project must go **beyond** what the lab already did.

| # | Option | Stakeholder | Core data |
|---|---|---|---|
| 1 | Recruitment shortlist under a budget | Sporting director / head of recruitment | StatsBomb events + Transfermarkt players, valuations, appearances |
| 2 | NBA shot strategy | General manager and head coach of one NBA team | NBA shots 2004–2025 |
| 3 | NFL decision policy: two-point tries, fourth downs or play-calling | Head coach of one NFL team | nflverse play-by-play 1999–2025 |
| 4 | Injury-risk monitoring | Medical and performance department of one NFL team (or the league's health and safety committee) | nflverse injury reports, snap counts, schedules |
| 5 | Match-day demand and ticket tiers | Commercial director of one football club | Transfermarkt games (attendance) and clubs (capacity) |
| 6 | Women's football analytics | Head of analysis of one women's club or national team | StatsBomb women's competitions |
| 7 | Tennis serve strategy | Coach of one professional player | Match Charting Project (shot-by-shot) |
| 8 | Open option | You propose it | Public data you verify |

### Option 1 — Recruitment shortlist under a budget

- **Decision.** The sporting director of a club you choose must replace a player in one position. Produce a shortlist of 3–5 players within a transfer budget and an age limit that you set and justify from the club's situation.
- **Data.** Either a league season (the course file `lab06_player_profiles.csv`: per-90 profiles of every Premier League 2015/16 player with ≥ 900 minutes; or another full StatsBomb season such as La Liga, Serie A, Bundesliga or Ligue 1 2015/16 built with your own prep script) or a tournament (Euro 2024, Copa América 2024, World Cup 2022, with the Lab 03 pipeline). Prices: Transfermarkt valuations at your decision date.
- **Minimum analysis.** Entity resolution between the sources with a match-quality report (Lab 03); role-specific metrics with a minutes threshold you justify; prices and ages **at the decision date** (no information from after it); a ranked shortlist; and a test of the method: a back-test (what happened to the players afterwards: value, minutes) or a sensitivity analysis of weights and thresholds.
- **Going further.** Action values (xT, Lab 10), similarity to the departing player, resale value from age curves (Lab 11), adjusting for team style (a possession team inflates its players' passing numbers).

### Option 2 — NBA shot strategy

- **Decision.** The general manager and head coach of an NBA team you choose ask whether to change the team's shot diet next season, how many points per game it is worth, and which players should take the extra shots.
- **Data.** NBA shots 2004–2025 (Lab 05). Seasons 2020–2022 store coordinates on another scale; check before mapping.
- **Minimum analysis.** Team versus league points per shot by zone with uncertainty and shrinkage for small samples (Lab 07); a counterfactual reallocation of shots with a bootstrap interval; a sensitivity analysis for diminishing returns (efficiency may fall as volume rises); player-level evidence on who can absorb the shots; a validation across team-seasons (did teams that changed their mix improve?).
- **Going further.** Shot-quality models by distance and player; lineup or opponent effects; the free-throw gap (the data have field goals only).

### Option 3 — NFL decision policy

- **Decision.** The head coach of an NFL team you choose wants a policy for **one** of: two-point tries after touchdowns; fourth downs using the team's own conversion and kicking ability (beyond the league-average card of Lab 14); or early-down play-calling (pass rate over expected, EPA).
- **Data.** nflverse play-by-play (`nflreadpy.load_pbp`), schedules.
- **Minimum analysis.** A decision model in **win probability**, not only expected points; team-specific inputs shrunk toward the league; validation of the probability model you use; a comparison with what the team actually did; the value of the policy in expected wins per season, with uncertainty.
- **Going further.** Opponent strength, timeouts, game state; how the policy should change with the point spread.

### Option 4 — Injury-risk monitoring (aggregated analysis only)

- **Decision.** The medical and performance department of an NFL team you choose (or the league's health and safety committee) asks one of: does playing on artificial turf raise reported lower-body injuries; do short-rest (Thursday) games raise injury reports; how many new reported injuries per position group should the roster plan for; would a workload alert rule (Lab 09) be useful in practice (alerts per week, precision, missed cases)?
- **Data.** nflverse injury reports, snap counts, schedules (surface, roof, rest days) and the player ID crosswalk, 2013 onwards.
- **Rules (data protection, non-negotiable).** Injury reports are health data about identifiable people (GDPR Art. 9). **Aggregated analysis only, never named individuals.** Drop names in the cell that loads the data; keep player IDs only inside the function that links tables; never display, export or commit a player-level table; suppress displayed cells with fewer than 5 cases; do not link the data to any other source about individual players (news, social media). The repository may contain only aggregated derived data. Breaking these rules caps the group-work mark at 40/100.
- **Minimum analysis.** Case definition and population at risk (new cases only); exposure-adjusted rates with confidence intervals; a Poisson or negative-binomial model with the obvious confounders (position, season, dome, home/away); no reverse causation (exposure measured before the injury); a clear statement that an injury report is a competitive document, not a diagnosis; a recommendation framed as planning and monitoring.

### Option 5 — Match-day demand and ticket tiers

- **Decision.** The commercial director of a football club you choose (any league with attendance in the Transfermarkt release) wants a fixture-level attendance forecast for next season and a proposal of price tiers (A/B/C games).
- **Data.** Transfermarkt `games` (attendance), `clubs` (stadium seats), `player_valuations` (opponent attractiveness). There are **no ticket prices** in the data.
- **Minimum analysis.** Cleaning of attendance and capacity (Lab 11, Section 4.1); features known **before** the game only; an out-of-time test (train on earlier seasons, test on the latest ones) against a naive benchmark; a treatment of sell-outs (observed attendance is then only a lower bound on demand); tiers and a revenue scenario in which the price response is an explicit, varied assumption, never an invented estimate.
- **Going further.** European and cup congestion, kick-off times or weather from another verified source, Tobit models for censoring, a test-and-learn pricing plan.

### Option 6 — Women's football analytics

- **Decision.** The head of analysis of a women's club or national team you choose must decide whether models built on men's data (expected goals, or another model from the course) can be used as they are, recalibrated, or must be rebuilt; and which team KPIs to report each week (or, alternatively, a recruitment shortlist within the league).
- **Data.** StatsBomb open data: FA WSL 2018/19–2020/21 and 2023/24, Frauen-Bundesliga 2023/24, Liga F 2023/24, Serie A Women 2023/24, NWSL 2018 and 2023, Women's World Cups 2019 and 2023, Women's Euros 2022 and 2025. The course file `lab06_shots.parquet` has men's and women's tournament shots.
- **Minimum analysis.** An evaluation on held-out women's data (log loss, calibration, a paired comparison with uncertainty); team KPIs and their relation to results, honest about small samples (12–16 teams per league); a club report built from your own numbers.
- **Framing.** Compare like with like. The question is which model is valid for the data, not whether one game is "better" than the other.

### Option 7 — Tennis serve strategy

- **Decision.** The coach of a professional player you choose (at least 1,500 charted first serves since 2020) asks whether the player should change where they serve (wide, body, T) on the deuce and advantage courts, by surface or under pressure.
- **Data.** The Match Charting Project (MCP) by Jeff Sackmann / Tennis Abstract and volunteer contributors: shot-by-shot codes for thousands of professional matches, men and women. Read `data_dictionary.txt` and the charting instructions before parsing the `1st` and `2nd` codes. (Sackmann's separate match-results repositories, `tennis_atp` and `tennis_wta`, are no longer published on GitHub; do not use unofficial copies of them.)
- **Minimum analysis.** Parsing with checks (compare your first-serve percentages with the MCP `stats` files); win rates by direction and court with uncertainty; the minimax test of Walker and Wooders (2001); a recommendation that accounts for the opponent's adaptation and for the selection of charted matches (volunteers chart famous players and big matches).
- **Licence.** CC BY-NC-SA 4.0: attribute the MCP, non-commercial use only, and any derived data in your repository must carry the same licence (say so in your README).

### Option 8 — Open option

A decision problem of your own, with a named stakeholder and real public data that loads without a login. Not allowed: Kaggle (needs login), `nba_api`/stats.nba.com, football-data.co.uk, FBref or Understat scraping, any source whose terms forbid it. Send a half-page description with a working data-loading snippet to the instructor before the proposal deadline. The project must not repeat a lab.

## 4. Milestones

| Milestone | When | What | Points (of the group-work 100) |
|---|---|---|---|
| Proposal | One week after Session 6 | One page using `templates/proposal_template.md`: stakeholder, decision question, focus, data with a loading check, planned method, validation plan, risks, roles | 5 |
| Progress check | Week after Session 11, 10-minute meeting with the instructor | A draft notebook that runs on the real data, one preliminary result you can explain, the plan to finish, and the meeting log so far | 5 |
| Final submission | Before Session 15 | Repository + decision report + contribution statement + AI-use statement + slides | 90 |
| Presentation | Session 15 | 10 minutes + 5 minutes of questions | separate 100 (Section 7.2) |

At the progress check, any member may be asked to run the notebook and explain a result. Groups that miss it lose the 5 points and must send a written progress note within 48 hours.

## 5. Deliverables

### 5.1 Repository

One repository per group (GitHub, private, shared with the instructor; or a zip on the course page). Name: `GP_<GroupNumber>_<short-title>`. Structure (copy `templates/README_template.md`):

```text
README.md            question, stakeholder, focus, how to reproduce (steps, time), data provenance summary
DATA.md              each source: URL, licence, date accessed, what you kept; a data dictionary of derived files
requirements.txt     packages and versions
prep/                scripts that download heavy data once and save compact derived files (documented)
data/                derived files only, each ≤ 50 MB (Option 4: aggregated files only)
notebooks/           executable notebooks, numbered in run order, plus their HTML exports
report/              decision report (PDF) and slides (PDF)
CONTRIBUTIONS.md     contribution statement (templates/contribution_statement.md)
MEETINGS.md          meeting log (templates/meeting_log.md)
AI_USE.md            AI-use statement (Section 9)
```

Reproducibility standard: from a fresh environment (Colab, Codespaces or a local venv), `pip install -r requirements.txt` and running the notebooks in order reproduces every number in the report, in under 10 minutes after the prep scripts have run once. Fix random seeds. No hard-coded results in markdown: print numbers from code.

### 5.2 Decision report (≤ 2,500 words)

PDF in `report/`. The word limit excludes tables, figure captions, references and appendices (appendices are not graded). Use `templates/report_outline.md`:

1. **Executive summary** (≤ 200 words): the recommendation first, with its main number and how confident you are.
2. Stakeholder, decision and what is at stake (money, points, wins, availability, revenue).
3. Data and its limits (provenance, cleaning, what the data cannot see).
4. Method and validation (why this method, what baseline it beats, how you tested it).
5. Results with uncertainty (intervals, sensitivity analyses).
6. Recommendation (concrete, actionable, with the expected value of acting on it).
7. **What would change our recommendation?** The assumptions and results it depends on most, and what new evidence would overturn it.
8. Ethics and data governance (consent, health data, fairness, licences).
9. References.

### 5.3 Presentation

Session 15: **10 minutes, then 5 minutes of questions.** Every member presents a part. Slides (PDF in `report/`): at most 12 content slides, plus title and appendix. Address the stakeholder, not the class: start from the decision, end with the recommendation. Questions are addressed to individual members, chosen by the instructor, about any part of the project. The talk is stopped at 11 minutes.

## 6. How the project is designed to need you, not a chatbot

Your focus (club, team, player, position, league) is unique to your group; the progress check and the Q&A ask you to run, explain and defend your own outputs; the report must quote numbers from your notebooks; and Section 7 of the report asks which of your own choices matters most. A generic answer cannot meet these requirements.

## 7. Rubrics

Levels: **Excellent** (90–100% of a criterion's points), **Good** (75–89%), **Adequate** (60–74%), **Weak** (below 60%).

### 7.1 Group work (100 points)

| Criterion | Pts | Excellent | Adequate | Weak |
|---|---:|---|---|---|
| Proposal (after S6) | 5 | Clear stakeholder and decision, data loading verified, realistic plan and validation idea | Question or data plan vague but workable | Missing, late or infeasible |
| Progress check (after S11) | 5 | Notebook runs on real data, one result explained by any member, credible plan | Partial pipeline, plan unclear | No working code or no show |
| **A. Decision framing and stakeholder value** | 12 | The decision, options and what is at stake are explicit; the analysis is designed around them; the recommendation answers the question asked | Question stated but analysis drifts from it | Topic, not a decision; no stakeholder logic |
| **B. Data engineering, provenance and reproducibility** | 18 | Runs top to bottom from a fresh environment; sources, licences and cleaning rules documented; checks (asserts, match-quality reports) throughout; no look-ahead leakage | Runs with minor fixes; provenance partial | Does not run, undocumented sources or leakage that invalidates results |
| **C. Analytical quality and validation** | 25 | Method fits the question and is justified against simpler options; beats a stated baseline on held-out or out-of-time data; uncertainty quantified (intervals, bootstrap, shrinkage); sensitivity analyses | Reasonable method with limited validation or uncertainty | Wrong method, in-sample only, or claims not supported by the analysis |
| **D. Insight, recommendation and uncertainty** | 20 | Concrete recommendation with its expected value and confidence, derived from the group's own numbers; trade-offs explained in the stakeholder's language | Recommendation present but generic or weakly linked to the results | No recommendation, or one contradicted by the results |
| **E. Limitations, ethics and reflection** | 8 | Names the assumptions the recommendation depends on most and what would change it; data-governance and licence issues handled | Generic limitations list | Missing, or rules broken (e.g. Option 4 data protection) |
| **F. Report and repository quality, contribution transparency** | 7 | Report within limit, clear figures with units; tidy repository; contribution statement, meeting log and AI-use statement complete and consistent | Some elements missing or inconsistent | Disorganised; statements missing |

### 7.2 Group presentation (100 points)

| Criterion | Pts | Excellent | Adequate | Weak |
|---|---:|---|---|---|
| **A. Narrative and decision relevance** | 20 | Opens with the decision, builds to one clear recommendation; a stakeholder could act on it | Clear topic, recommendation buried or vague | A tour of analyses with no decision |
| **B. Evidence and visual communication** | 20 | Few, well-chosen charts with labelled axes and units; every chart supports a claim; numbers rounded sensibly | Charts correct but cluttered or unexplained | Unreadable or misleading visuals |
| **C. Method explained at the right level** | 15 | Method and validation explained in plain words, with why it can be trusted | Method described but not justified | Jargon without explanation, or method misrepresented |
| **D. Recommendation, uncertainty and limitations** | 15 | States confidence and the main risk; says what would change the recommendation | Mentions uncertainty in general terms | Overclaims; no limitations |
| **E. Questions** | 20 | Every member asked answers correctly and precisely about their own and the group's work | Answers mostly right but vague | Members cannot explain the work |
| **F. Delivery and timing** | 10 | Every member speaks; within 10 minutes; smooth hand-overs | Slightly over time or uneven | Over time (stopped), or a member does not speak |

A member who does not present receives 0 for the group presentation unless absent with an approved excuse, in which case an individual oral check on the project replaces it. If a member clearly cannot answer questions about the group's work, the instructor may lower that member's presentation mark by up to 10 points.

## 8. Individual contribution: statement, meeting log and peer evaluation

- **Contribution statement** (`CONTRIBUTIONS.md`): who did what, using the roles in the template, signed by all members.
- **Meeting log** (`MEETINGS.md`): date, who attended, decisions, actions and owners. One line per meeting is enough; it must be kept during the project, not written at the end.
- **Peer evaluation** (anonymous): within 48 hours after Session 15, each member fills in the form in `templates/peer_evaluation_form.md` **privately** through the course page (not in the repository). You rate each teammate (not yourself) from 1 to 5 on five criteria: contribution to the analysis and code; contribution to the report and presentation; reliability (deadlines, meetings); quality of work; collaboration and communication. Teammates never see individual ratings.

**How marks are adjusted.**

1. Your peer score $P_i$ is the mean of all ratings you receive (all criteria, all raters). The team mean $\bar P$ is the mean of the members' peer scores.
2. Your factor is $F_i = P_i / \bar P$, limited to the range 0.85–1.15 (that is, ±15%). Differences under 3% are ignored ($F_i = 1$).
3. Your individual mark for each group component (group work and group presentation) is the group mark × $F_i$, capped at 100.
4. If you do not submit the form, your own factor cannot exceed 1.00.
5. The instructor reviews every adjustment against the contribution statement and the meeting log, may discount ratings that are clearly not genuine (for example, identical extreme ratings for everyone), and meets the group if the evidence conflicts. Cases of no contribution at all go beyond the ±15% range and are handled under the programme's academic rules.

*Example.* Group mark 80. Peer scores 4.5, 4.2, 4.0 and 3.1, so $\bar P = 3.95$. Factors: 1.139, 1.063, 1.013 (under 3%, so 1.00) and 0.785 (limited to 0.85). Individual marks: 91.1, 85.1, 80.0 and 68.0.

## 9. Use of generative AI

The course encourages critical use of GenAI tools: to write or debug code, look up methods, or improve your English. You are responsible for every number and claim. Acknowledging AI use does not lower your mark; not acknowledging it is a breach of IE's academic-honesty rules. Put one of these statements in `AI_USE.md` and at the end of the report:

> I acknowledge the use of [AI system and link] to [specify how you used it]. The prompts used include [list of prompts]. The output of these prompts was used to [explain how you used the outputs in your work].

> No content generated by AI technologies has been used in this assignment.

For a group, list the uses of each member. A submission without a statement is incomplete: you will be asked to add it within 24 hours, otherwise 5 points are deducted from the group-work mark.

## 10. Late submissions and other rules

- Proposal and final repository: −10 points for each started day late, up to 3 days; after 3 days the component is not graded (0), unless an extension was approved in advance by the programme office. The presentation takes place in Session 15 and cannot be moved.
- Cite every data source as its licence requires (StatsBomb, nflverse, Transfermarkt/dcaribou, Dominic Samangy and the NBA, the Match Charting Project). Do not commit raw StatsBomb or MCP files to a public repository; derived, compact files are fine within the licence.
- No personal data about students in the repository. Peer evaluations are confidential and handled by the instructor only.

---
**Sources and licences.** StatsBomb open data (StatsBomb public data user agreement; credit StatsBomb). Transfermarkt data via [dcaribou/transfermarkt-datasets](https://github.com/dcaribou/transfermarkt-datasets) (CC0). NBA shots by Dominic Samangy ([DomSamangy/NBA_Shots_04_25](https://github.com/DomSamangy/NBA_Shots_04_25)), from the NBA statistics API. [nflverse](https://github.com/nflverse) (CC-BY 4.0). [Match Charting Project](https://github.com/JeffSackmann/tennis_MatchChartingProject) (CC BY-NC-SA 4.0). Walker, M., & Wooders, J. (2001). Minimax play at Wimbledon. *American Economic Review*, 91(5), 1521–1538. https://doi.org/10.1257/aer.91.5.1521
