from pathlib import Path
import geopandas as gpd
import numpy as np
import pandas as pd

# from datatypes import (
#     xx
# )

RAW_CRIMES = Path(__file__).parent.parent / "raw-data/chicago_crimes_2001_20261106.csv"
CLEAN_CRIMES = Path(__file__).parent.parent / "clean-data/clean_chicago_crimes_data.csv"
IUCR = Path(__file__).parent.parent / "raw-data/chicago_pd_iucr_codes.csv"
CHICAGO_NBHD_SHP = Path(__file__).parent.parent / "clean-data/chicago_neighborhoods/chicago_neighborhoods.shp"

CHICAGO_NBHD_GEOJSON = Path(__file__).parent.parent / "clean-data/chicago_neighborhoods.geojson"
# NOTE: PUT GEOJSON LOCATION WHERE NEEDED FOR INTERACTIVE MAP 

FBI_CODE_MAPPING = {
    # Violent Crime
    "01A": "Violent",
    "02": "Violent",
    "03": "Violent",
    "04A": "Violent",
    "04B": "Violent",
    # Property Crime
    "05": "Property",
    "06": "Property",
    "07": "Property",
    "09": "Property",
}


def process_crime_data():
    """
    Clean NYC restaurant inspections dataset and export results to a CSV. This includes:
        (1) Rename columns
        (2) Filter for periods of interest
        (3) Map cuisine types to relevant cuisine groups
        (4) Fill missing values for violation code and description
        (5) Replace "Not Applicable" label in critical flag column
        (6) Add a unique ID column
    """
    df = pd.read_csv(RAW_CRIMES)

    # Rename columns to lowercase and remove spaces
    df = df.rename(
        columns={
            "ID": "id",
            "Date": "date",
            "IUCR": "iucr",
            "Arrest": "arrest",
            "Domestic": "domestic",
            "FBI Code": "fbi_code",
            "Latitude": "latitude",
            "Longitude": "longitude",
        }
    )

    ### SEE IF WANT TO JUST USE THE YEAR COLUMN THAT THEY HAVE

    # Exclude records where year is 2026 (not a full year's worth of data)
    df["date"] = pd.to_datetime(df["date"], format="mixed")
    df["year"] = df["date"].dt.year
    df = df[(df["year"] < 2026)]

    # Drop date column (only require year) and arrest column (filtered for 
    # Arrest = True when downloading dataset)
    df = df.drop(columns=["arrest", "date"])

    # Map crime to crime category (Violent, Property, Others)
    df["category"] = df["fbi_code"].map(FBI_CODE_MAPPING).fillna("Others")

    return df

    ### Count nulls in iucr???


    # # Create new columns to map cuisine type to whether it is Asian (1 for Asian,
    # # 0 for non-Asian), and to the specific cuisine group
    # df["asian_cuisine"] = df["cuisine"].isin(ASIAN_CUISINE_MAPPING).astype(int)
    # df["cuisine_group"] = df["cuisine"].map(CUISINE_GROUP_MAPPING)

    # # Fill missing values for violation code and violation description (only
    # # entries in the VIOLATION CODE column are considered to be violations given
    # # discrepancies in the dataset)
    # df = df.fillna({"violation_code": "No violation", "violation_desc": "No violation"})

    # # Replace "Not Applicable" to "Non-Food Safety Related" in critical_flag
    # # column for clearer explanation
    # df.loc[df["critical_flag"] == "Not Applicable", "critical_flag"] = (
    #     "Non-Food Safety Related"
    # )

    # # Update violation code 09A mistakenly classified as "Critical" to be
    # # classified as "Not Critical"
    # df.loc[df["violation_code"] == "09A", "critical_flag"] = "Not Critical"

    # # Create new columns to map critical violations to their respective critical
    # # violation areas and group names; non-critical violations are indicated as
    # # "0" and "Not applicable" respectively
    # df["critical_area"] = np.where(
    #     df["critical_flag"] == "Critical", df["violation_code"].str[1], "0"
    # )
    # df["critical_area_name"] = df["critical_area"].map(CRITICAL_VIOLATION_MAPPING)


def process_iucr_data():
    """
    xxx
    """
    df = pd.read_csv(IUCR)

    # Rename columns to lowercase and remove spaces
    df = df.rename(
        columns={
            "IUCR": "iucr",
            "PRIMARY DESCRIPTION": "primary_type",
            "SECONDARY DESCRIPTION": "secondary_type",
            "INDEX CODE": "index_code",
            "ACTIVE": "active",
        }
    )

    # Change case of primary_type and secondary_type strings
    df["primary_type"] = df["primary_type"].str.capitalize()
    df["secondary_type"] = df["secondary_type"].str.capitalize()

    # Drop index_code and active columns as historical categories may be applicable for crimes in the past
    df = df.drop(columns=["index_code", "active"])

    return df


def merge_crimes_iucr():
    """
    xxx
    """
    merged_df = pd.merge(process_crime_data(), process_iucr_data(), on="iucr", how="left")
    
    merged_df.to_csv(CLEAN_CRIMES, index=False)


def convert_shp_geojson():
    """
    xxx
    """
    gdf = gpd.read_file(CHICAGO_NBHD_SHP).to_crs(epsg=4326)
    gdf.to_file(CHICAGO_NBHD_GEOJSON, driver="GeoJSON")


if __name__ == "__main__":
    # merge_crimes_iucr()
    convert_shp_geojson()
