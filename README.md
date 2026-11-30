# MBDS Sports Analytics — Python Labs

Hands-on materials for the MBDS Sports Analytics course. The labs use Python
throughout. The BIP Advanced Sports Analytics course is a pedagogical and
subject-matter reference, but its R implementation is not a prerequisite.

## Course sequence

| Lab | Topic | Status |
|---:|---|---|
| 01 | Moneyball and Pythagorean expectation | Ready |
| 02 | Sports data: results, events, tracking and cleaning | Ready |
| 03 | Data wrangling and integration | Ready |
| 04 | Home advantage and COVID-19 ghost games | Ready |
| 05 | Visualization and the three-point revolution | Ready |
| 06 | Machine learning: expected goals and player roles | Ready |
| 07 | Predicting games and player performance | Ready |
| 08 | Team dynamics, passing networks and physical load | Ready |
| 09 | Injury and workload analytics | Ready; adapted from BIP concepts to Python |
| 10 | Frontiers: expected threat and pitch control | Ready |
| 11 | The business of sport | Ready |
| 12 | Broadcast tracking with SkillCorner data | Ready |
| 13 | Case study: Bayer Leverkusen 2023/24 | Ready |
| 14 | Decision analytics: NFL fourth-down choices | Ready |

The numbering follows the intended teaching sequence. Missing numbers are
planned labs, not missing files caused by installation.

## Run in Google Colab

This is a private repository. Sign in to Colab, then select **File → Open notebook
→ GitHub → Include private repos** and authorize GitHub access for your course
account. Use the links below after connecting your account.

For labs with a **Colab only** setup cell, first download the course ZIP from
GitHub using **Code → Download ZIP**. Run the setup cell and select that ZIP
when prompted. The cell loads the data needed by the lab into the Colab runtime.
Run the remaining cells in order. To save edits, use **File → Save a copy in Drive**.

### If Colab says “Notebook not found”

1. While signed in to GitHub with course repository access, download the ZIP
   from **Code → Download ZIP** and extract it on your computer.
2. In [Colab](https://colab.research.google.com/), choose **File → Upload
   notebook** and select the `.ipynb` inside the extracted `labs/` folder.
3. If the lab has a **Colab only** setup cell, give it the original ZIP when
   prompted. Keep the ZIP for later labs.

Uploading the notebook this way uses your GitHub access to download the files
and does not require Colab to connect to GitHub.

| Lab | Open in Colab |
|---|---|
| Lab 01 — Moneyball and the Pythagorean expectation | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab01_moneyball.ipynb) |
| Lab 02 — Sports data: what it looks like and how to clean it | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab02_sports_data.ipynb) |
| Lab 03 — Integrating event data and market values: Euro 2024 | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab03_integration.ipynb) |
| Lab 04 — Home advantage and the COVID-19 ghost games | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab04_home_advantage.ipynb) |
| Lab 05 — The three-point revolution: visualization and multivariate analysis | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab05_visualization.ipynb) |
| Lab 06 — Machine learning in sports: expected goals and player roles | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab06_machine_learning.ipynb) |
| Lab 07 — Predicting games and players | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab07_predicting_outcomes.ipynb) |
| Lab 08 — Team dynamics and physical load | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab08_team_dynamics_load.ipynb) |
| Lab 09 — Injury analytics with NFL injury reports | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab09_injury_nfl.ipynb) |
| Lab 10 — Frontiers: expected threat and pitch control | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab10_frontiers.ipynb) |
| Lab 11 — The business of sport: player prices, positional value and full stadiums | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab11_business.ipynb) |
| Lab 12 — Tracking, wearables and AI | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab12_tracking_wearables_ai.ipynb) |
| Lab 13 — Case study: Bayer Leverkusen 2023/24, "Neverkusen" no more | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab13_leverkusen.ipynb) |
| Lab 14 — Case study II: fourth-down decisions in the NFL | [Open in Colab](https://colab.research.google.com/github/iedaejin/sports-analytics-labs/blob/main/labs/lab14_fourth_down.ipynb) |

## Run in GitHub Codespaces

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/iedaejin/sports-analytics-labs?quickstart=1)

1. Click the badge (or **Code → Codespaces → Create codespace on main**).
2. Wait for the container to build; `requirements.txt` installs automatically
   (first launch takes a few minutes).
3. Open any notebook in `labs/` and pick the **Python 3.12** kernel when asked.

Prefer JupyterLab? In the Codespace terminal run
`jupyter lab --no-browser --port 8888` and open the forwarded port.

Codespaces stop after 30 minutes of inactivity; your files are kept until the
codespace is deleted. Push your work (or download it) before deleting it.

## Interactive Python tutorial (Quarto Live)

[Open the tutorial in Codespaces](https://codespaces.new/iedaejin/sports-analytics-labs?quickstart=1)

This is a private repository: students need repository access and a GitHub
account. When creating a Codespace, choose **main** and wait for the environment
to build. Quarto installs automatically, and the tutorial starts on port **4200**.
Open **Sports Analytics tutorial** from the **Ports** tab if it does not open in
a browser automatically. Existing Codespaces need **Codespaces: Rebuild Container**
once to install the updated tools and startup configuration.

The tutorial contains three Moneyball/forecasting Python exercises with hints,
worked solutions and immediate feedback. Replace the blanks in the browser's
code editor and click **Run Code**. The examples are hypothetical teaching data.
No Python or Quarto installation is needed on the student's computer. The first
browser Python runtime download requires internet access.

This is formative practice: browser answers are not collected or saved as grades.
Copy answers you want to keep into a Python file and download or commit it.
Stop the Codespace when finished; usage counts against the account or organisation
paying for it.

If the preview stops, run this in the Codespace terminal:

```bash
quarto preview interactive --host 0.0.0.0 --port 4200 --no-browser
```

To edit the tutorial, open `interactive/index.qmd`. To check and build it:

```bash
python3 interactive/check_exercises.py
quarto render interactive
```

Jupyter remains available on port 8888 for the full lab notebooks.

## Local setup

From this directory, create an isolated environment and install the lab
dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
jupyter lab
```

Open notebooks from `labs/`. They resolve the supplied datasets from `data/`
when Jupyter is launched from this project directory.

Some notebooks can retrieve open data from the internet when it is not
available locally. For a reliable classroom session, use the compact files
already supplied in `data/` and run the relevant script in `prep/` only when a
dataset needs to be rebuilt.

## Design principles

- Python-first examples using pandas, seaborn/matplotlib and scikit-learn.
- Real sports questions before techniques: every method serves a decision.
- Baselines before complex models and temporal splits before random splits.
- Reproducible, compact classroom data with provenance explained in each lab.
- Interpretation, uncertainty, ethics and limitations alongside prediction.
- A multi-sport progression, with football as the main thread rather than the
  only application.

## Project structure

```text
sports-analytics-labs/
├── labs/          # Student-facing Jupyter notebooks
├── data/          # Compact, classroom-ready datasets
├── prep/          # Scripts that rebuild selected datasets
├── README.md
└── requirements.txt
```

## Immediate production backlog

1. Execute every notebook in a clean environment and fix hidden state,
   dependency and network assumptions.
2. Add instructor versions or solution keys and student-release versions.
3. Align slides and Blackboard release materials with the canonical course
   guide and assessment plan.

## Classroom data snapshots

`data/lab07_league_results.csv` contains complete 2024/25 domestic-league
results for England, Spain, Italy, Germany and France (1,752 matches), retrieved
on 20 October 2026 from the Transfermarkt datasets (dcaribou) public release:
`https://pub-e682421888d945d684bcae8890b0ec20.r2.dev/data/games.csv.gz`.
Source: <https://github.com/dcaribou/transfermarkt-datasets>, CC0. Columns retain
the source game ID, league, season, round, actual date, teams and goals.
Lab 07 Section 3 and its instructor solution use this fixed local snapshot.
The Premier League cutoff is 1 January 2025: 189 training games and 191 later
games, including the postponed Everton–Liverpool fixture labelled round 15.
This date split is independent of the fixture's round label.

The Lab 09 Liverpool files are reduced teaching extracts from the public R
package [injurytools](https://cran.r-project.org/package=injurytools). They use
player codes and contain the fields needed for the survival exercise.
