# Auto Theft in Toronto: Where Is It Really Worst?

Auto thefts in Toronto tripled to a peak of 11,260 in 2023, then fell 43% by 2025, in 142 of 158 neighbourhoods. Comparing the same months (January–September), 2026 is up 6.4%, not down 22% as my Assignment 2 said. Per person, West Humber-Clairville is the worst, at 13.3 thefts per 1,000 residents: 5.7 times the city rate.

This project extends my Assignment 2 report on Toronto Police auto theft data with 2021 Census populations, so neighbourhoods can be compared per person, and is built to run again when a new theft release arrives.

## Data sources

| Dataset | Source | Downloaded | One row is |
|---|---|---|---|
| Auto theft | [Toronto Police Service – Auto Theft Open Data](https://data.tps.ca/datasets/TorontoPS::auto-theft-open-data/about), cleaned in my A2: `earlier-work/auto_theft_clean.csv.gz` | Provided with Assignment 2 (course file) | One reported auto theft, 2014-01-01 to 2026-09-29 |
| Neighbourhood population | [City of Toronto – Neighbourhood Profiles](https://open.toronto.ca/dataset/neighbourhood-profiles/): `data/raw/neighbourhood-profiles-2021-158-model.xlsx` | 2026-12-13 | One census measure; the 158 neighbourhoods are the columns |

The two are joined on the neighbourhood number (`hood_158`). Files in `data/raw/` and `earlier-work/` are never edited.

### Adding fresh data

*To be completed with the rerun.*

## How to run it

**Needs:** Python 3.11 or newer, and the packages in `requirements.txt`:

```
pip install -r requirements.txt
```

**Run the notebooks in this order** (in VS Code or Jupyter, use Run All):

1. `notebooks/01-explore.ipynb`: first look at the census data and how it matches the thefts
2. `notebooks/02-clean.ipynb`: cleans the thefts, joins population, writes `data/clean/thefts_clean.csv.gz`
3. `notebooks/03-story.ipynb`: the story, its charts and the key numbers

Each notebook has a **settings cell** at the top. It's the only place to change file names or years.

## Functions

All in `notebooks/theft_tools.py`:

| Function | Why it exists | Used in |
|---|---|---|
| `load_population` | The census flip (pick two rows, transpose, rename, make whole numbers) is awkward, so it's one function instead of the same lines copied. The population row name is a setting, so it's easy to change. | 01-explore, 02-clean |
| `check_join` | Shows which neighbourhood numbers appear on only one side. It has to run again on every new theft release, because that's when a new or renumbered neighbourhood would slip through. | 02-clean, every rerun |
| `thefts_per_year` | Reused from my A2 (Q1, `groupby("occ_year").size()`), plus a "same months only" option so a part-year like 2026 compares fairly. | 03-story chapter 1, key numbers |
| `rate_per_1000` | The fair comparison (thefts ÷ population × 1,000). It's needed for two years (the 2023 peak and 2025), so it's one function, not pasted twice. It leaves out NSA thefts, which have no population. | 03-story chapters 2 and 3, key numbers |
| `bar_chart` | One consistent, readable chart for ranked neighbourhoods (largest at the top), so the charts match. | 03-story chapters 2 and 3 |

## Project layout

```
earlier-work/   my Assignment 2 report and its data, unchanged
data/raw/       downloaded files, never edited
data/clean/     written by 02-clean
notebooks/      the three notebooks and theft_tools.py
```
