from pathlib import Path
from src.api_connector import connect_drive
from src.get_file import get_data_gsheet 
from src.db_connector import db_import

BASE_PATH = Path().cwd()
API_FILE_PATH = BASE_PATH / "api"

GSHEET_LINK = {
    
}

def main():
    df = get_data_gsheet(
        id="1y3D3eOTEq_ezCyZG7OkW2H9Gxs3uvyNB",
        gid="1449379625"
    )

    db_import(df, "mt_loc_data", "wh") 
    return df

main()

