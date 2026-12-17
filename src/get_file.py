import pandas as pd
from io import BytesIO


def get_data_gsheet(id, gid):
    url = f"https://docs.google.com/spreadsheets/d/{id}/export?format=csv&gid={gid}"
    df = pd.read_csv(url, dtype="string")
    return df
