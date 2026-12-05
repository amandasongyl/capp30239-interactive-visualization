from pathlib import Path

# Paths to raw crimes and IUCR files
RAW_CRIMES = Path(__file__).parent.parent / "raw-data/chicago_crimes_2001_20261106.csv"
RAW_IUCR = Path(__file__).parent.parent / "raw-data/chicago_pd_iucr_codes.csv"

# Path to clean and merged crimes file
CLEAN_CRIMES = Path(__file__).parent.parent / "clean-data/clean_chicago_crimes_data.csv"

# Paths to neighborhood shapefile and GeoJSON file
CHICAGO_NBHD_SHP = Path(__file__).parent.parent / "clean-data/chicago_neighborhoods/chicago_neighborhoods.shp"
CHICAGO_NBHD_GEOJSON = Path(__file__).parent.parent / "clean-data/chicago_neighborhoods.geojson"

# Path to CSV file with point data that have been spatially matched with neighborhoods
JOINED_CRIMES_NBHD = (
    Path(__file__).parent.parent / "clean-data/joined_crimes_nbhd.csv"
)

# Paths to directory and files containing summarized crime metrics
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

# Mapped crimes to relevant crime category
CRIME_CAT_MAPPING = {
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

# Mapped crimes to FBI code description
FBI_CODE_MAPPING = {
    "01A": "Homicide - 1st or 2nd Degree", 
    "01B": "Involuntary Manslaughter / Reckless Homicide with Vehicle",
    "02": "Sexual Assault",
    "03": "Robbery",
    "04A": "Aggravated Assault",
    "04B": "Aggravated Battery",
    "05": "Burglary", 
    "06": "Larceny - Theft", 
    "07": "Motor Vehicle Theft", 
    "08A": "Simple Assault", 
    "08B": "Simple Battery", 
    "09": "Arson", 
    "10": "Forgery and Counterfeiting", 
    "11": "Fraud", 
    "12": "Embezzlement", 
    "13": "Stolen Property", 
    "14": "Vandalism", 
    "15": "Weapons", 
    "16": "Prostitution", 
    "17": "Sex Offense - Criminal Sexual Abuse", 
    "18": "Drug Abuse Violations", 
    "19": "Gambling", 
    "20": "Offenses Against Family and Children / Involving Children", 
    "21": "Driving Under the Influence", 
    "22": "Liquor Laws", 
    "24": "Disorderly Conduct", 
    "26": "Miscellaneous Non-index Offenses"
}
