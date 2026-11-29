from pathlib import Path
import pandas as pd

# from datatypes import (
#     BORO_SUMMARY,
#     CD_SUMMARY,
#     CLEAN_INSPECTIONS,
#     CUISINE_SUMMARY,
#     JOINED_INSPECTIONS_CDS,
#     JOINED_INSPECTIONS_TRACTS,
#     QUARTERLY_SUMMARY,
#     SUMMARY_DIR,
#     TRACT_SUMMARY,
#     YEARLY_SUMMARY,
# )

JOINED_CRIMES_NBHD = (
    Path(__file__).parent.parent / "clean-data/joined_crimes_nbhd.csv"
)

SUMMARY_DIR = Path(__file__).parent.parent / "clean-data/crimes_summary"
CLASSIFICATIONS_SUMMARY = (
    Path(__file__).parent.parent / "clean-data/crimes_summary/summary_classifications.csv"
)
FBI_CODE_SUMMARY = (
    Path(__file__).parent.parent / "clean-data/crimes_summary/summary_fbi_code.csv"
)

CHOROPLETH_SUMMARY = (
    Path(__file__).parent.parent / "clean-data/crimes_summary/summary_choropleth.json"
)
# NOTE: PUT JSON LOCATION WHERE NEEDED FOR INTERACTIVE MAP 


def summarize_classifications(group, file_type, dest_path):
    """
    xxx
    """
    df = pd.read_csv(JOINED_CRIMES_NBHD)

    summary_df = df.groupby(group).size().reset_index(name="count")
    
    if not SUMMARY_DIR.exists():
        SUMMARY_DIR.mkdir()

    if file_type == "csv":
        summary_df.to_csv(dest_path, index=False)
    else:
        summary_df.to_json(dest_path, orient="records")


if __name__ == "__main__":
    summarize_classifications(["year", "category"], "csv", CLASSIFICATIONS_SUMMARY)
    summarize_classifications(["year", "category", "fbi_code"], "csv", FBI_CODE_SUMMARY)
    summarize_classifications(["year", "primary_type", "secondary_type", "domestic", "nbhd_id"], "json", CHOROPLETH_SUMMARY)
