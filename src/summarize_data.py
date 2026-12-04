import pandas as pd

from datatypes import (
    CHOROPLETH_SUMMARY,
    CLASSIFICATIONS_SUMMARY,
    FBI_CODE_SUMMARY,
    JOINED_CRIMES_NBHD,
    SUMMARY_DIR,
)


def summarize_classifications(group, file_type, dest_path):
    """
    Summarize counts based on specified fields and export summary to a new file.

    Parameters:
        group: Columns in the source CSV that will be used to group data
        file_type: Destination file type
        dest_path: Path to file that will contain the specified summarized data
    """
    df = pd.read_csv(JOINED_CRIMES_NBHD)

    # Obtain counts for each specified group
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
    summarize_classifications(
        ["year", "primary_type", "secondary_type", "nbhd_id"],
        "json",
        CHOROPLETH_SUMMARY,
    )
