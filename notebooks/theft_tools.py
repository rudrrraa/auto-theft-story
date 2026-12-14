"""Functions used by more than one notebook in the auto theft project."""
import pandas as pd


def load_population(path, pop_row):
    """Reshape the census profile into one row per neighbourhood.

    The census file has measures as rows and neighbourhoods as columns,
    so this picks the neighbourhood number and population rows and flips them.
    Returns columns: neighbourhood, hood_158, population.

    Used in: 02-clean (the join). Written first in 01-explore.
    """
    raw = pd.read_excel(path, sheet_name="hd2021_census_profile")
    raw = raw.set_index(raw.columns[0])
    rows = raw.loc[["Neighbourhood Number", pop_row]]
    pop = rows.T.reset_index()
    pop.columns = ["neighbourhood", "hood_158", "population"]
    return pop.astype({"hood_158": int, "population": int})


def check_join(left, right, key):
    """Print which key values are found on only one side of a join.

    Returns two sorted lists: keys only in left, keys only in right.

    Used in: 02-clean (thefts with census), and again when a fresh
    theft release is added, to catch new or renamed neighbourhoods.
    """
    left_keys = set(left[key].dropna())
    right_keys = set(right[key].dropna())
    only_left = sorted(left_keys - right_keys)
    only_right = sorted(right_keys - left_keys)
    print(f"Matched: {len(left_keys & right_keys)}")
    print(f"Only in left:  {len(only_left)} {only_left}")
    print(f"Only in right: {len(only_right)} {only_right}")
    print(f"Left rows with no {key}: {left[key].isna().sum()}")
    return only_left, only_right
