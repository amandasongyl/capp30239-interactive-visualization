import geopandas as gpd
import numpy as np
import pandas as pd

from datatypes import (
    ACS_ASIAN_POP_ID,
    ACS_HH_INC_ID,
    ACS_POP_ID,
    ASIAN_CUISINE_MAPPING,
    BOROUGH_MAPPING,
    CLEAN_ACS_NYC,
    CLEAN_INSPECTIONS,
    CRITICAL_VIOLATION_MAPPING,
    CUISINE_GROUP_MAPPING,
    MERGED_NYC_TRACTS_DIR,
    MERGED_NYC_TRACTS_SHP,
    NYC_SHP,
    RAW_ACS_NYC,
    RAW_INSPECTIONS,
)


def process_inspections_data():
    """
    Clean NYC restaurant inspections dataset and export results to a CSV. This includes:
        (1) Rename columns
        (2) Filter for periods of interest
        (3) Map cuisine types to relevant cuisine groups
        (4) Fill missing values for violation code and description
        (5) Replace "Not Applicable" label in critical flag column
        (6) Add a unique ID column
    """
    df = pd.read_csv(RAW_INSPECTIONS)

    # Rename columns to remove spaces
    df = df.rename(
        columns={
            "CAMIS": "camis",
            "BORO": "boro",
            "ZIPCODE": "zipcode",
            "CUISINE DESCRIPTION": "cuisine",
            "INSPECTION DATE": "inspection_date",
            "VIOLATION CODE": "violation_code",
            "VIOLATION DESCRIPTION": "violation_desc",
            "CRITICAL FLAG": "critical_flag",
            "SCORE": "score",
            "GRADE": "grade",
            "GRADE DATE": "grade_date",
            "Latitude": "latitude",
            "Longitude": "longitude",
        }
    )

    # Exclude records where year is 2026 (not a full year's worth of data)






    # Create new columns for inspection year and quarter
    df["inspection_date"] = pd.to_datetime(df["inspection_date"])
    df["inspection_year"] = df["inspection_date"].dt.year
    df["inspection_quarter"] = df["inspection_date"].dt.to_period("Q").astype(str)

    # Filter for 2023Q4-2026Q3 (excludes 1900 which represents restaurants that
    # have not had an inspection yet)
    df = df[(df["inspection_year"] >= 2023)]
    df = df[~df["inspection_quarter"].isin(["2023Q1", "2023Q2", "2023Q3", "2026Q4"])]

    # Create new columns to map cuisine type to whether it is Asian (1 for Asian,
    # 0 for non-Asian), and to the specific cuisine group
    df["asian_cuisine"] = df["cuisine"].isin(ASIAN_CUISINE_MAPPING).astype(int)
    df["cuisine_group"] = df["cuisine"].map(CUISINE_GROUP_MAPPING)

    # Fill missing values for violation code and violation description (only
    # entries in the VIOLATION CODE column are considered to be violations given
    # discrepancies in the dataset)
    df = df.fillna({"violation_code": "No violation", "violation_desc": "No violation"})

    # Replace "Not Applicable" to "Non-Food Safety Related" in critical_flag
    # column for clearer explanation
    df.loc[df["critical_flag"] == "Not Applicable", "critical_flag"] = (
        "Non-Food Safety Related"
    )

    # Update violation code 09A mistakenly classified as "Critical" to be
    # classified as "Not Critical"
    df.loc[df["violation_code"] == "09A", "critical_flag"] = "Not Critical"

    # Create new columns to map critical violations to their respective critical
    # violation areas and group names; non-critical violations are indicated as
    # "0" and "Not applicable" respectively
    df["critical_area"] = np.where(
        df["critical_flag"] == "Critical", df["violation_code"].str[1], "0"
    )
    df["critical_area_name"] = df["critical_area"].map(CRITICAL_VIOLATION_MAPPING)

    # Add ID column with arbitrary IDs for each record
    df["id"] = df.index

    df.to_csv(CLEAN_INSPECTIONS, index=False)


def process_acs_data():
    """
    Load the relevant data from the ACS file, impute negative or zero values in
    household income, add required computations and columns, and save the merged
    dataframe to a new CSV.
    """
    # Read in ACS CSV file and specify columns of interest
    acs_df = pd.read_csv(
        RAW_ACS_NYC,
        usecols=[
            "COUNTY",
            "TRACTA",
            "TL_GEO_ID",
            ACS_POP_ID,
            ACS_ASIAN_POP_ID,
            ACS_HH_INC_ID,
        ],
        dtype={"TRACTA": "str", "TL_GEO_ID": "str"},
    )

    # Impute negative values (i.e., missing) in household income with the mean
    # of their positive values
    mean_hh_inc = round(acs_df.loc[acs_df[ACS_HH_INC_ID] > 0, ACS_HH_INC_ID].mean())
    acs_df.loc[acs_df[ACS_HH_INC_ID] < 0, ACS_HH_INC_ID] = mean_hh_inc

    # Rename population, race, and income column names
    acs_df = acs_df.rename(
        columns={
            ACS_POP_ID: "population",
            ACS_ASIAN_POP_ID: "asian_pop",
            ACS_HH_INC_ID: "med_hh_inc",
        }
    )

    # Add calculation of percentage of Asian population per tract as a new column;
    # assign 0 to tracts with population of 0
    acs_df["asian_pct"] = np.where(
        acs_df["population"] > 0, acs_df["asian_pop"] / acs_df["population"], 0
    )

    # Add new columns on borough name and borough code based on the county
    acs_df[["boro", "boro_code"]] = pd.DataFrame(
        acs_df["COUNTY"].map(BOROUGH_MAPPING).tolist(), index=acs_df.index
    )

    # Add new column that combines borough code and tract ID as an identifier to
    # be used for matching to other datasets
    acs_df["boro_tract"] = acs_df["boro_code"] + acs_df["TRACTA"]

    acs_df.to_csv(CLEAN_ACS_NYC, index=False)


def add_acs_shp():
    """
    Add NYC ACS data to census tract shapefiles as attributes, and save to new
    NYC census tract shapefiles containing the merged attributes.
    """
    tracts_shp = gpd.read_file(NYC_SHP)
    acs_df = pd.read_csv(CLEAN_ACS_NYC, dtype={"boro_tract": "str"})

    updated_tracts = tracts_shp.merge(
        acs_df, left_on="boroct2020", right_on="boro_tract", how="left"
    )

    if not MERGED_NYC_TRACTS_DIR.exists():
        MERGED_NYC_TRACTS_DIR.mkdir()

    updated_tracts.to_file(MERGED_NYC_TRACTS_SHP)


if __name__ == "__main__":
    process_inspections_data()
    process_acs_data()
    add_acs_shp()
