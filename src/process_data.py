import geopandas as gpd
import pandas as pd

from datatypes import (
    CHICAGO_NBHD_GEOJSON,
    CHICAGO_NBHD_SHP,
    CLEAN_CRIMES,
    CRIME_CAT_MAPPING,
    FBI_CODE_MAPPING,
    RAW_CRIMES,
    RAW_IUCR,
)


def process_crime_data():
    """
    Clean Chicago crimes dataset and return a dataframe. This includes:
        (1) Renaming columns
        (2) Excluding 2026 from analysis (not a full year)
        (3) Removing unused columns
        (4) Mapping crimes to relevant crime category and FBI code description
        (5) Creating new column that combines FBI code and description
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

    # Exclude records where year is 2026 (not a full year's worth of data)
    df["date"] = pd.to_datetime(df["date"], format="mixed")
    df["year"] = df["date"].dt.year
    df = df[(df["year"] < 2026)]

    # Drop date column (only require year) and arrest column (filtered for
    # Arrest = True when downloading dataset)
    df = df.drop(columns=["arrest", "date"])

    # Map crime to crime category (Violent, Property, Other) and to FBI code description
    df["category"] = df["fbi_code"].map(CRIME_CAT_MAPPING).fillna("Other")
    df["fbi_code_desc"] = df["fbi_code"].map(FBI_CODE_MAPPING).fillna("NA")

    # Create combined column with fbi_code and fbi_code_desc
    df["fbi_code_combined"] = df["fbi_code"] + " - " + df["fbi_code_desc"]

    return df


def process_iucr_data():
    """
    Clean Chicago crimes IUCR codes dataset and return a dataframe. This includes:
        (1) Renaming columns
        (2) Changing capitalization of primary and secondary crime types
        (3) Removing unused columns
    """
    df = pd.read_csv(RAW_IUCR)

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

    # Drop index_code and active columns as historical categories may be applicable
    df = df.drop(columns=["index_code", "active"])

    return df


def merge_crimes_iucr():
    """
    Merge processed crimes dataset and processed IUCR codes dataset on IUCR code,
    and save the merged dataframe to a new CSV.
    """
    merged_df = pd.merge(
        process_crime_data(), process_iucr_data(), on="iucr", how="left"
    )

    merged_df.to_csv(CLEAN_CRIMES, index=False)


def convert_shp_geojson():
    """
    Save the Chicago neighborhoods GeoPandas file as a GeoJSON file.
    """
    gdf = gpd.read_file(CHICAGO_NBHD_SHP).to_crs(epsg=4326)
    gdf.to_file(CHICAGO_NBHD_GEOJSON, driver="GeoJSON")


if __name__ == "__main__":
    merge_crimes_iucr()
    convert_shp_geojson()
