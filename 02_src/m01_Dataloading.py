import pandas as pd
from config.settings import RAW_DATA_FILE


def load_data():
    df = pd.read_csv(RAW_DATA_FILE)
    return df