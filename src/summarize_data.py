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


# def create_summary(year_start, all_years, group, source_csv, dest_csv):
#     """
#     Summarize data based on specified fields by computing key inspections metrics,
#     and export summary results to a new CSV.

#     Parameters:
#         year_start: Year in which we want the summary to be based on / begin from
#                     (2023, 2024, 2025, or 2026)
#         all_years: True if summary should include all data from year_start,
#                    False if it should include only data in year_start
#         group: Columns in the source CSV that will be used to group data
#         source_csv: Path to CSV that contains relevant fields for the summary
#         dest_csv: Path to CSV that will contain the specified summarized data
#     """
#     df = pd.read_csv(source_csv)

#     if all_years:
#         df = df[df["inspection_year"] >= year_start]
#     else:
#         df = df[df["inspection_year"] == year_start]

#     # Create helper columns to indicate if a violation is by an Asian cuisine
#     # restaurant, if a critical violation has occurred, and if a critical
#     # violation is by an Asian cuisine restaurant
#     df["asian_violation"] = (df["asian_cuisine"] == 1) & (
#         df["violation_code"] != "No violation"
#     )
#     df["critical_violation"] = (df["violation_code"] != "No violation") & (
#         df["critical_flag"] == "Critical"
#     )
#     df["asian_critical_violation"] = (
#         (df["asian_cuisine"] == 1)
#         & (df["violation_code"] != "No violation")
#         & (df["critical_flag"] == "Critical")
#     )

#     # Create base summary metrics aggregated by the specified group
#     summary_df = (
#         df.groupby(group)
#         .agg(
#             res_inspected=("camis", "nunique"),
#             asian_res_inspected=(
#                 "camis",
#                 lambda x: x[df.loc[x.index, "asian_cuisine"] == 1].nunique(),
#             ),
#             res_violations=(
#                 "camis",
#                 lambda x: x[
#                     df.loc[x.index, "violation_code"] != "No violation"
#                 ].nunique(),
#             ),
#             res_critical_violations=(
#                 "camis",
#                 lambda x: x[df.loc[x.index, "critical_violation"] == 1].nunique(),
#             ),
#             num_inspections=(
#                 "camis",
#                 lambda x: len(
#                     set(
#                         zip(
#                             df.loc[x.index, "camis"], df.loc[x.index, "inspection_date"]
#                         )
#                     )
#                 ),
#             ),
#             asian_num_inspections=(
#                 "camis",
#                 lambda x: (
#                     df.loc[x.index]
#                     .loc[
#                         lambda rows: rows["asian_cuisine"] == 1,
#                         ["camis", "inspection_date"],
#                     ]
#                     .drop_duplicates()
#                     .shape[0]
#                 ),
#             ),
#             num_violations=("violation_code", lambda x: (x != "No violation").sum()),
#             asian_num_violations=("asian_violation", "sum"),
#             num_critical_violations=("critical_violation", "sum"),
#             asian_num_critical_violations=("asian_critical_violation", "sum"),
#         )
#         .reset_index()
#     )

#     # Create additional summary metrics that are normalized
#     # Overarching summary metrics
#     summary_df["perc_res_violations"] = (
#         summary_df["res_violations"] / summary_df["res_inspected"]
#     )
#     summary_df["perc_res_critical_violations"] = (
#         summary_df["res_critical_violations"] / summary_df["res_inspected"]
#     )
#     summary_df["inspections_per_res"] = (
#         summary_df["num_inspections"] / summary_df["res_inspected"]
#     )

#     # Violations per restaurant (overall, Asian, non-Asian)
#     summary_df["violations_per_res"] = (
#         summary_df["num_violations"] / summary_df["res_inspected"]
#     )
#     summary_df["asian_violations_per_res"] = (
#         summary_df["asian_num_violations"] / summary_df["asian_res_inspected"]
#     )
#     summary_df["nonasian_violations_per_res"] = (
#         summary_df["num_violations"] - summary_df["asian_num_violations"]
#     ) / (summary_df["res_inspected"] - summary_df["asian_res_inspected"])

#     # Critical violations per restaurant (overall, Asian, non-Asian)
#     summary_df["critical_violations_per_res"] = (
#         summary_df["num_critical_violations"] / summary_df["res_inspected"]
#     )
#     summary_df["asian_critical_violations_per_res"] = (
#         summary_df["asian_num_critical_violations"] / summary_df["asian_res_inspected"]
#     )
#     summary_df["nonasian_critical_violations_per_res"] = (
#         summary_df["num_critical_violations"]
#         - summary_df["asian_num_critical_violations"]
#     ) / (summary_df["res_inspected"] - summary_df["asian_res_inspected"])

#     # Violations per inspection (overall, Asian, non-Asian)
#     summary_df["violations_per_inspection"] = (
#         summary_df["num_violations"] / summary_df["num_inspections"]
#     )
#     summary_df["asian_violations_per_inspection"] = (
#         summary_df["asian_num_violations"] / summary_df["asian_num_inspections"]
#     )
#     summary_df["nonasian_violations_per_inspection"] = (
#         summary_df["num_violations"] - summary_df["asian_num_violations"]
#     ) / (summary_df["num_inspections"] - summary_df["asian_num_inspections"])

#     # Critical violations per inspection (overall, Asian, non-Asian)
#     summary_df["critical_violations_per_inspection"] = (
#         summary_df["num_critical_violations"] / summary_df["num_inspections"]
#     )
#     summary_df["asian_critical_violations_per_inspection"] = (
#         summary_df["asian_num_critical_violations"]
#         / summary_df["asian_num_inspections"]
#     )
#     summary_df["nonasian_critical_violations_per_inspection"] = (
#         summary_df["num_critical_violations"]
#         - summary_df["asian_num_critical_violations"]
#     ) / (summary_df["num_inspections"] - summary_df["asian_num_inspections"])

#     if not SUMMARY_DIR.exists():
#         SUMMARY_DIR.mkdir()

#     summary_df.to_csv(dest_csv, index=False)


if __name__ == "__main__":
    summarize_classifications(["year", "category"], "csv", CLASSIFICATIONS_SUMMARY)
    summarize_classifications(["year", "category", "fbi_code"], "csv", FBI_CODE_SUMMARY)
    summarize_classifications(["year", "primary_type", "secondary_type", "domestic", "nbhd_id"], "json", CHOROPLETH_SUMMARY)
    # create_summary(2023, True, "inspection_year", CLEAN_INSPECTIONS, YEARLY_SUMMARY)
    # create_summary(
    #     2023, True, "inspection_quarter", CLEAN_INSPECTIONS, QUARTERLY_SUMMARY
    # )
    # create_summary(2025, False, "cuisine_group", CLEAN_INSPECTIONS, CUISINE_SUMMARY)
    # create_summary(2025, False, "boro", CLEAN_INSPECTIONS, BORO_SUMMARY)
    # create_summary(2025, False, "tract_id", JOINED_INSPECTIONS_TRACTS, TRACT_SUMMARY)
    # create_summary(2025, False, ["cd_id", "boro"], JOINED_INSPECTIONS_CDS, CD_SUMMARY)
