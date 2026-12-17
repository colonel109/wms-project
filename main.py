from pathlib import Path
from src.api_connector import connect_drive
from src.get_file import get_data_gsheet 
from src.db_connector import db_import

BASE_PATH = Path().cwd()
API_FILE_PATH = BASE_PATH / "api"


def main():
    df = get_data_gsheet(
        id="1t1HMPbEw2gjQkB07qmJPLMS-ffvGhi3s",
        gid="1445131201"
    )

    db_import(df, "new_loc_data", "wh") 
    return df
main()