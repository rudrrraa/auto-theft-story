"""Functions used by more than one notebook in the auto theft project."""
import pandas as pd
import matplotlib.pyplot as plt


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


def thefts_per_year(df, same_months_only=False):
    """Count thefts per year. With same_months_only=True, count only the months
    every year has data for, so a partial year compares fairly.

    Comes from my A2 (Q1, df.groupby("occ_year").size()), now with the fair option.
    Used in: 03-story chapter 1 and the key numbers cell.
    """
    if same_months_only:
        df = df[df["same_months"]]
    return df.groupby("occ_year").size()


def rate_per_1000(df, year):
    """Thefts per 1,000 residents in each neighbourhood for one year.
    NSA thefts are left out (no population). Sorted highest rate first.

    Used in: 03-story chapters 2 and 3, and the key numbers cell.
    """
    rows = df[(df["occ_year"] == year) & df["population"].notna()]
    counts = rows.groupby(["neighbourhood", "population"]).size().reset_index(name="thefts")
    counts["rate"] = counts["thefts"] / counts["population"] * 1000
    return counts.set_index("neighbourhood").sort_values("rate", ascending=False)


def bar_chart(values, title, xlabel):
    """Horizontal bar chart of a Series, largest at the top.

    Used in: 03-story chapters 2 and 3.
    """
    fig, ax = plt.subplots(figsize=(8, 5))
    values.sort_values().plot.barh(ax=ax)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("")
    plt.tight_layout()
    plt.show()


def load_thefts(path, first_year=2014):
    """Read a theft file and return it in my A2 format (11 lowercase columns).

    Accepts either my cleaned A2 file, which is returned as it is, or a raw
    download from the Toronto Police portal, which is converted:
    - dates are stored in UTC, so they are turned into Toronto local dates
      (my A2 file was one day early for thefts in daylight-saving months);
    - one row per vehicle, so repeats of EVENT_UNIQUE_ID are dropped;
    - thefts before `first_year` are dropped, as in my A2;
    - "NSA" neighbourhoods become a missing number and the name "NSA".

    Used in: 02-clean, to load the A2 file and every new police release.
    """
    df = pd.read_csv(path, low_memory=False)
    if "EVENT_UNIQUE_ID" not in df.columns:
        return df

    def local_date(col):
        utc = pd.to_datetime(df[col], format="%m/%d/%Y %I:%M:%S %p", utc=True)
        return utc.dt.tz_convert("America/Toronto").dt.tz_localize(None).dt.normalize()

    occ = local_date("OCC_DATE")
    out = pd.DataFrame({
        "event_unique_id": df["EVENT_UNIQUE_ID"],
        "report_date": local_date("REPORT_DATE").dt.strftime("%Y-%m-%d"),
        "occ_date": occ.dt.strftime("%Y-%m-%d"),
        "occ_year": occ.dt.year,
        "occ_month": occ.dt.month_name(),
        "occ_dow": df["OCC_DOW"],
        "occ_hour": df["OCC_HOUR"],
        "location_type": df["LOCATION_TYPE"],
        "premises_type": df["PREMISES_TYPE"],
        "hood_158": pd.to_numeric(df["HOOD_158"], errors="coerce"),
        "neighbourhood": df["NEIGHBOURHOOD_158"].str.replace(r"\s*\(\d+\)$", "", regex=True),
    })
    out = out.drop_duplicates("event_unique_id")
    out = out[out["occ_year"] >= first_year]
    return out.reset_index(drop=True)
