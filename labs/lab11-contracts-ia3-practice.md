# Lab 11 · NFL contracts and the salary cap

**IA3 preparation · 15 minutes · Python and pandas**

You are helping a GM compare QB contracts against a budget of 6% of the signing-year salary cap. These fictional tables use the join keys and cap-share convention from IA3. Run the Python blocks in order. With pandas installed, the exercise works offline.

At the March 2025 decision date, assume the contract data cut-off is 31 December 2024. Signing years stand in for exact dates. The example omits restructures and void years.

~~~python
import pandas as pd

contracts = pd.DataFrame(
    [
        ("QB01", "J. Reed", 2022, 2022, 4, 0.021),
        ("QB01", "J. Reed", 2025, 2022, 3, 0.084),
        ("QB02", "J. Reed", 2023, 2017, 3, 0.054),
        ("QB03", "M. Lane", 2024, 2018, 1, 0.071),
        ("QB04", "A. Cole", 2024, 2016, 2, 0.045),
    ],
    columns=["gsis_id", "name", "year_signed", "draft_year", "years", "apy_cap_pct"],
)
stats = pd.DataFrame(
    [
        ("QB01", 2024, 185, 0.07),
        ("QB02", 2024, 420, 0.12),
        ("QB03", 2024, 290, 0.10),
        ("QB05", 2024, 110, -0.02),
    ],
    columns=["player_id", "season", "dropbacks", "epa_per_dropback"],
)
~~~

## Build the view available at the decision date

Filter out future signings before choosing the latest known contract for each player. An outer join exposes records missing on either side. Use the ID because the name “J. Reed” identifies two players.

~~~python
decision_year = 2025
known = contracts.loc[contracts.year_signed < decision_year]
latest = known.sort_values("year_signed").drop_duplicates("gsis_id", keep="last")
performance = stats.loc[stats.season == decision_year - 1]
audit = latest.merge(
    performance,
    left_on="gsis_id",
    right_on="player_id",
    how="outer",
    validate="one_to_one",
    indicator=True,
)
counts = audit["_merge"].value_counts()
print(f"Performance rows with contract: {counts['both']}/{len(performance)}")
print(f"Players with known contract and performance: {counts['both']}/{len(latest)}")
print(audit[["gsis_id", "player_id", "name", "_merge"]].to_string(index=False))
~~~

## Read pay as a percentage of the cap

A value of 0.054 means 5.4% of the signing-year cap. For this exercise, a deal is in force for the 2025 season if its last covered season is 2025 or later. An expired player's previous average annual pay (APY) is historical context. Estimate a free agent's price separately.

~~~python
matched = audit.loc[audit["_merge"].eq("both")].copy()
matched["last_covered_season"] = matched.year_signed + matched.years - 1
matched["rookie_deal"] = matched.year_signed.eq(matched.draft_year)
matched["in_force"] = matched.last_covered_season.ge(decision_year)
matched["cap_pct_points"] = matched.apy_cap_pct * 100
matched["under_budget_current_deal"] = matched.in_force & matched.apy_cap_pct.le(0.06)
print(matched[[
    "gsis_id", "rookie_deal", "in_force", "cap_pct_points",
    "dropbacks", "epa_per_dropback", "under_budget_current_deal",
]].to_string(index=False))
~~~

## Your turn

1. Explain which contract and which performance record went unmatched. What could each omission do to a shortlist?
2. Which matched veteran has a current deal within the budget? How would you treat the rookie deal when fitting a veteran-pay benchmark?
3. Set the budget to 5%. Explain how the answer changes and what additional evidence the GM would need before pursuing the free agent.
