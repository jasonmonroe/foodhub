# preprocess.py

import pandas as pd
import config

def load_data():
    return pd.read_csv(config.SOURCE_FILE)


def clean_data(df:pd.DataFrame):

