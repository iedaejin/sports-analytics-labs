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
