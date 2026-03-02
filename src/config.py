from pathlib import Path
from typing import List, Optional

"""
Global configuration for the Rhea Soil Nutrient Prediction project.

Adjust the paths and column names here to match the official competition data.
"""


# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

BASE_DIR: Path = Path(__file__).resolve().parents[1]
DATA_DIR: Path = BASE_DIR / "data"
RAW_DIR: Path = DATA_DIR / "raw"
EXTERNAL_DIR: Path = DATA_DIR / "external"
PROCESSED_DIR: Path = DATA_DIR / "processed"
SUBMISSIONS_DIR: Path = BASE_DIR / "submissions"

RAW_DIR.mkdir(parents=True, exist_ok=True)
EXTERNAL_DIR.mkdir(parents=True, exist_ok=True)
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
SUBMISSIONS_DIR.mkdir(parents=True, exist_ok=True)

# Expected raw CSV files (update if your names differ)
TRAIN_FILE: Path = RAW_DIR / "Train.csv"
TEST_FILE: Path = RAW_DIR / "Test.csv"
SAMPLE_SUB_FILE: Path = RAW_DIR / "SampleSubmission.csv"
DATA_DICTIONARY_FILE: Path = RAW_DIR / "dataset_data_dictionary.csv"


# ---------------------------------------------------------------------------
# Column names – adjust to match the competition data dictionary
# ---------------------------------------------------------------------------

# ID column uniquely identifying samples / locations
ID_COL: str = "ID"

# Location and date columns – update if different in the data
LAT_COL: str = "Latitude"   # e.g. "Latitude"
LON_COL: str = "Longitude"  # e.g. "Longitude"
DATE_COL: str = "Sample_Date"  # e.g. "Sample_Date" or "Date"
DEPTH_COL: Optional[str] = "Depth"  # set to None if not present

# Target nutrient columns (13 targets as per challenge description)
TARGET_COLS: List[str] = [
    "Target_Al",
    "Target_B",
    "Target_Ca",
    "Target_Cu",
    "Target_Fe",
    "Target_K",
    "Target_Mg",
    "Target_Mn",
    "Target_N",
    "Target_Na",
    "Target_P",
    "Target_S",
    "Target_Zn",
]


# ---------------------------------------------------------------------------
# Earth Engine / EO feature settings
# ---------------------------------------------------------------------------

# If you have a Google Cloud project linked to Earth Engine, you can set it here.
# Otherwise, leave as None and ee.Initialize() will use your default account.
EE_PROJECT: Optional[str] = None

# Sentinel-2 configuration
S2_COLLECTION: str = "COPERNICUS/S2_SR_HARMONIZED"
S2_CLOUD_PCT: int = 30
S2_DAYS_WINDOW: int = 30  # days around soil sampling date
S2_BUFFER_M: int = 100    # radius around point (meters)

# CHIRPS rainfall configuration
CHIRPS_COLLECTION: str = "UCSB-CHG/CHIRPS/DAILY"
CHIRPS_DAYS_BACK: int = 90
CHIRPS_BUFFER_KM: int = 5


# ---------------------------------------------------------------------------
# WorldClim configuration (static climate rasters)
# ---------------------------------------------------------------------------

WORLDCLIM_DIR: Path = EXTERNAL_DIR / "worldclim"
WORLDCLIM_DIR.mkdir(parents=True, exist_ok=True)

# Expect files like wc2.1_2.5m_bio_1.tif, ..., wc2.1_2.5m_bio_19.tif in WORLDCLIM_DIR
WORLDCLIM_BIO_FILES = {
    f"bio{i}": WORLDCLIM_DIR / f"wc2.1_2.5m_bio_{i}.tif" for i in range(1, 20)
}


# ---------------------------------------------------------------------------
# Modeling configuration
# ---------------------------------------------------------------------------

RANDOM_STATE: int = 42
N_FOLDS: int = 5

