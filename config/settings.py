from pathlib import Path

# Project root directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Dataset directories
RAW_DATA_DIR = BASE_DIR / "01_DATASET" / "Raw Dataset"
PROCESSED_DATA_DIR = BASE_DIR / "01_DATASET" / "Processed dataset"

# Raw dataset file
RAW_DATA_FILE = RAW_DATA_DIR / "Swiggy Food Delivery Data Analysis.csv"

# Output directories
OUTPUT_DIR = BASE_DIR / "03_Outputs"
CHARTS_DIR = OUTPUT_DIR / "charts"
REPORTS_DIR = OUTPUT_DIR / "reports"
INSIGHTS_DIR = OUTPUT_DIR / "insights"

# Documentation directory
DOCUMENTATION_DIR = BASE_DIR / "04_Documentation"

