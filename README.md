# Auto Theft in Toronto: Where Is It Really Worst?

Auto thefts in Toronto tripled to a peak of 11,260 in 2023, then fell 43% by 2025, in 142 of 158 neighbourhoods. Comparing the same months (January–September), 2026 is up 7.0%, not down 22% as my Assignment 2 said. Per person, West Humber-Clairville is the worst, at 13.3 thefts per 1,000 residents: 5.7 times the city rate.

This project extends my Assignment 2 report on Toronto Police auto theft data with 2021 Census populations, so neighbourhoods can be compared per person, and is built to run again when a new theft release arrives.

## Data sources

| Dataset | Source | Downloaded | One row is |
|---|---|---|---|
| Auto theft (used now) | [Toronto Police Service – Auto Theft Open Data](https://data.tps.ca/datasets/TorontoPS::auto-theft-open-data/about), **Download → CSV**: `data/raw/Auto_Theft_Open_Data_4481082360476864088.csv` | 2026-12-13 | One stolen vehicle (a theft with several vehicles has several rows); `load_thefts` keeps one row per theft, from 2014 on. Data to 2026-09-30 |
| Auto theft (A2 file) | The same source, cleaned for my A2: `earlier-work/auto_theft_clean.csv.gz` | Provided with Assignment 2 (course file) | One reported auto theft, 2014-01-01 to 2026-09-29 |
| Neighbourhood population | [City of Toronto – Neighbourhood Profiles](https://open.toronto.ca/dataset/neighbourhood-profiles/): `data/raw/neighbourhood-profiles-2021-158-model.xlsx` | 2026-12-13 | One census measure; the 158 neighbourhoods are the columns |

The two are joined on the neighbourhood number (`hood_158`). Files in `data/raw/` and `earlier-work/` are never edited.

### Adding fresh data

1. Download the newest CSV from the [Auto Theft Open Data](https://data.tps.ca/datasets/TorontoPS::auto-theft-open-data/about) page (**Download → CSV**).
2. Save it in `data/raw/` exactly as downloaded. A new release is a new file: don't delete or edit the old one.
3. In the settings cell of `notebooks/02-clean.ipynb`, set `THEFT_FILE` to the new file name.
4. If a newer year is now complete, set `RATE_YEAR` in the settings cell of `notebooks/03-story.ipynb` to it.
5. Run All in `02-clean`, then in `03-story`. Check the `check_join` output in `02-clean`: any neighbourhood number listed there is new or renumbered and needs a look.
6. Compare the key numbers cell in `03-story` with the story text, and update every sentence whose number changed.

`load_thefts` converts the raw police format (UTC dates, one row per vehicle, uppercase columns) into the format the notebooks use, so nothing else needs editing. The first rerun, with the 13 December 2026 download, changed the January–September comparison from +6.4% to +7.0%: my A2 file had most dates one day early.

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
| `load_thefts` | Reads either my A2 file or a raw police download and returns the same 11 columns, so a new release is just a new file and one setting. It turns UTC times into Toronto dates (my A2 file was one day early), keeps one row per theft and drops thefts before 2014. | 02-clean, every new release |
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
