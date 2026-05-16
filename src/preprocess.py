# preprocess.py

import pandas as pd
from src.config import SOURCE_FILE

def load_data():
    return pd.read_csv(SOURCE_FILE)
