# Open project — Your own sports decision

**Sports Analytics · MBDS · Individual assignment 3 of 3**

| | |
|---|---|
| Weight | 10% of the final grade (individual work totals 30%: scouting 10%, league simulation 10%, open project 10%) |
| Linked component | The individual mini-seminar (10%) presents this project: see Section 7 |
| Mode | Individual |
| Covers | Any part of the course (Labs 01–14) |
| Due | Proposal and final submission dates are on the course page |
| Expected effort | 10–12 hours |

## 1. The idea

In the scouting and league-simulation assignments, the course chose the decision for you. In this project you choose it. Pick a sport, a stakeholder and a decision that matters to them, and answer it with data in one of three formats:

- **Dashboard:** an interactive view that a named person would use to make a recurring decision (for example, a performance coach checking weekly load, or a ticketing manager setting prices).
- **Simulation:** a model of a match, season, tournament, draft or policy that tests "what if" questions (for example, the value of a rule change, a tournament format, or a substitution policy).
- **Data analysis:** a question answered with real data, a baseline and a measure of uncertainty (for example, "Does a new coach improve results?" or "Which pitch zones do our full-backs leave open?").

A good project is small and sharp: one question, one stakeholder, one clear answer with honest uncertainty. A large project that answers nothing precisely will score less than a small one done well.

## 2. Proposal (required, not graded)

Before you start, submit a proposal of at most 150 words on the course page with:

1. the **decision question** and the **stakeholder** who owns it;
2. the **format** (dashboard, simulation or data analysis);
3. the **data**: source, licence and size, with a link;
4. the **key assumption** you expect to defend in the mini-seminar.

The instructor approves the topic or asks for a change within a week. Topics must be distinct across the class: if two proposals are too close, the later one is asked to change. You may not reuse the tournament, league or question of your own scouting or league-simulation assignment, or of your team's datathon. You may reuse code and methods from the labs.

## 3. Minimum requirements by format

Every project, whatever the format, needs: a stated decision and stakeholder, documented data provenance, a **baseline** to compare against, a **measure of uncertainty**, and an explicit list of **assumptions**.

| Format | Minimum requirements |
|---|---|
| Dashboard | Built in Python (for example Streamlit, Dash, Panel, or Plotly/ipywidgets in a notebook). At most three views. Each view answers a question the stakeholder asks, shows a benchmark or baseline, and shows uncertainty or sample size where relevant. Runs from a fixed data snapshot, not a live feed. |
| Simulation | At least 10,000 simulated runs, with the Monte Carlo error reported. Every input parameter is listed with its value and source. The model is checked against reality at least once (for example, it reproduces a known season or tournament). A sensitivity analysis varies at least two key assumptions. |
| Data analysis | Real data (no synthetic data as the main evidence). A baseline model or comparison group. Uncertainty for the main result (interval, bootstrap or posterior). If the claim is predictive, out-of-sample or temporal validation; if it is causal, an explicit discussion of confounders and of what the design can and cannot show. |

## 4. Data

Use data that you are allowed to use and share in class: open data (for example StatsBomb open data, nflverse, Transfermarkt datasets, SkillCorner or Metrica open data, NBA shot data), data you collect yourself, or data from a source whose licence you quote. State the licence and credit the source in the notebook and the memo.

Do not use personal health information about identifiable people. If you use injury or wearable data, use public, aggregated or de-identified data, as in Lab 09. Do not scrape websites whose terms forbid it.

## 5. Deliverables and format

Upload to the course page:

- `OP_<Surname>_<Name>.ipynb` (or a `.zip` with the app code for a dashboard): runs top to bottom on a fresh environment with no manual steps, in less than 10 minutes. Include a `requirements.txt` if you use packages that are not in the course environment.
- `OP_<Surname>_<Name>.html`: the executed notebook exported to HTML. For a dashboard, add three screenshots, or a link to a video of at most two minutes, that show each view working.
- `OP_<Surname>_<Name>_memo.pdf`: a memo to your stakeholder of at most 500 words and at most two charts. It states the decision, the answer, how sure you are, and what you recommend. End with a short paragraph **"What would change my recommendation"**.

In the notebook, include an **assumption log**: a table with each important assumption, why you made it, and what would happen if it were wrong. Mark the one you will defend in the mini-seminar. Every number in your memo must be printed in your executed notebook. Put the AI-use statement (Section 9) at the end of the notebook.

## 6. Rubric (100 points)

| Criterion | Points | Excellent (90–100%) | Good (70–89%) | Satisfactory (50–69%) | Insufficient (< 50%) |
|---|---|---|---|---|---|
| Decision question and stakeholder | 15 | Specific decision, named stakeholder, clear success measure | Clear question, stakeholder vague | Topic rather than decision | No decision |
| Data, provenance and reproducibility | 20 | Licensed, credited source; quality checks with counts; runs top to bottom | Minor gaps in checks or documentation | Runs with manual steps; provenance unclear | Does not run or data cannot be traced |
| Method, baseline and validation | 25 | Method fits the question; meets the format's minimum requirements; baseline and validation or reality check done well | Requirements met with minor errors | Baseline or validation missing | Method wrong for the question |
| Assumptions stated and tested | 15 | Assumption log complete; key assumptions tested with a sensitivity analysis or alternative specification | Log complete; limited testing | Assumptions listed, not tested | Assumptions hidden |
| Recommendation and limitations | 15 | Actionable, honest about uncertainty; specific "what would change my recommendation" | Clear; some limits missing | Mostly describes methods | Missing or not supported by the notebook |
| Quality of notebook, dashboard and memo | 10 | Clean, readable, labelled charts with units and sources; memo in plain language | Minor issues | Hard to follow | Poor or missing |

**Deductions.** Notebook or app does not run: −10. Word limit exceeded: −5 for every started 10% over. Topic not approved, or changed after approval without notice: the submission is capped at 50 points.

**Late submissions.** −10 points for each started day late, up to 3 days; after 3 days the submission is not graded (0), unless an extension was approved in advance by the programme office.

## 7. Link to the mini-seminar (10%, graded separately)

In your mini-seminar you present this project's result and **defend one key assumption** from your assumption log. Each slot is seven minutes: a five-minute talk and two minutes of questions. Submit a PDF of at most five content slides before your slot. A strong seminar shows the result, the assumption, and what changes, with numbers, if the assumption is wrong. The seminar rubric is in `ASSESSMENT_PLAN_2026.md`. The schedule is published on the course page.

## 8. Suggested starting points

These are examples only; your own idea is welcome.

| Format | Example question | Useful labs |
|---|---|---|
| Dashboard | Which players need a lighter session this week, given their recent external load? | 08, 12 |
| Dashboard | How full will each home match be, and which ones need a promotion? | 11 |
| Simulation | How would a 48-team World Cup format change the chance that the best teams reach the final? | 07 |
| Simulation | How many points does a promoted team need, and what does each extra goal of squad quality add? | 07 |
| Data analysis | Did the 2022 World Cup's long stoppage times change late-goal rates? | 03, 13 |
| Data analysis | Are NBA teams' three-point percentages early in the season a reliable guide to the rest of it? | 05, 07 |

## 9. Use of generative AI

The course encourages critical use of GenAI tools (syllabus AI policy): you may use them to write or debug code, to look up methods, or to improve your English. You are responsible for every number and claim: check them against your own outputs. Acknowledging AI use does not lower your grade; not acknowledging it is a breach of IE's academic-honesty rules. End the notebook with one of these statements:

> I acknowledge the use of [AI system and link] to [specify how you used it]. The prompts used include [list of prompts]. The output of these prompts was used to [explain how you used the outputs in your work].

> No content generated by AI technologies has been used in this assignment.

A submission without a statement is incomplete: you will be asked to add it within 24 hours, otherwise 5 points are deducted.

The project is designed so that a generic AI answer is not enough: each student defends their own question, data and assumption in person in the mini-seminar.
