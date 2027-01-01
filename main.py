import pandas as pd
from pathlib import Path
import psycopg2
from sqlalchemy import create_engine
import re, questionary
from openpyxl import load_workbook
from openpyxl.utils.dataframe import dataframe_to_rows


conn = create_engine("postgresql+psycopg2://postgres:daesang2026@10.15.7.59/daesang_db_main")
psyconn = psycopg2.connect(
    database = "daesang_db_main",
    user = "postgres",
    password = "daesang2026",
    host = "10.15.7.59"
)


BASE_PATH= Path().cwd() 
UD_FILE_PATH=BASE_PATH / "data" / "update_from_file"
UD_SAP_PATH=BASE_PATH / "data" / "update_from_sap"
SQLS_STMT_PATH = BASE_PATH / "sqls"
TEMPALTE_PATH = BASE_PATH / "templates"


def create_path(path_to_check: list):
    for path in path_to_check:
        if not path.exists():
            path.mkdir(parents=True, exist_ok=True)

def get_file(data_path):
    file_list = [file for file in data_path.glob("*.xls*") if not file.name.startswith("~")]

    if len(file_list) > 1:
        print("Có nhiều hơn 1 file!")
        return

    elif not file_list:
        print("Không tìm thấy file!")
        return

    selected_file = file_list[0]
    return selected_file
    
def read_excel(file_path: Path, rename_dict: dict, sheetname=None):
    if not file_path:
        return

    if not sheetname:
        sheetname = pd.ExcelFile(file_path).sheet_names[0]

    df = pd.read_excel(file_path, dtype="string", sheet_name=sheetname)
    df = df[rename_dict.keys()]

    df = df.rename(columns=rename_dict)
    return df

def import_to_db(df:pd.DataFrame, tablename:str, con):
    df.to_sql(
        name=tablename,
        schema='wh',
        con=con,
        if_exists='replace',
        index=False
    )

def sql_exec(sql_path: Path):
    sql_stmt = Path(sql_path).read_text(encoding="utf-8")

    con = psycopg2.connect(
        database="daesang_db_main",
        user="postgres",
        password="daesang2026",
        host="10.15.7.59"
    )

    with con.cursor() as cur:
        cur.execute(sql_stmt)
        con.commit()
    con.close()
    cur.close()

def update_from_sap_file():
    file=get_file(data_path=UD_SAP_PATH)
    rename_dict = {
        "#": "index",
        "Code": "code",
        "BP Code": "business_partner_code",
        "BP Name": "business_partner_name",
        "Group Code": "bp_group_code_sap",
        "Group Name": "bp_group_name_sap",
        "LineId": "lineid",
        "Location Code": "location_code",
        "Location Name": "location_name",
        "Location Address": "location_address",
        "USE YN": "is_active",
        "Remark": "remark"
    }

    df=read_excel(file, rename_dict=rename_dict)
    import_to_db(
        df=df,
        tablename="update_storeloc",
        con=conn
    )

    sql_stmt = BASE_PATH / "sqls" / "insert_info_from_sap.sql"
    sql_exec(sql_stmt)
    return

def update_from_file():
    file=get_file(data_path=UD_FILE_PATH)
    rename_dict = {
        "id": "id",
        "location_name": "location_name",
        "location_address": "location_address",
        "ward": "ward",
        "district": "district",
        "city": "city"
    }
    df=read_excel(file, rename_dict=rename_dict, sheetname="update")
    import_to_db(df, tablename="update_storecode_info_file", con=conn)
    sql_exec(
        sql_path= BASE_PATH / "sqls" / "insert_info_from_file.sql"
    )

def fetch_data(sql:str):
    sql_stmt = Path(sql).read_text(encoding="utf-8")
    conn = psycopg2.connect(
        database = "daesang_db_main",
        user = "postgres",
        password = "daesang2026",
        host = "10.15.7.59"
    )
    with conn.cursor() as cur:
        cur.execute(sql_stmt)
        df = pd.DataFrame(cur.fetchall(), columns=[c[0] for c in cur.description])

    cur.close()
    conn.close()

    return df


def batch_create_terrirory():
    sql_stmt = """
        select * from wh.location_code lc
        where lc.location_address is not null and city is null
    """

    df = fetch_data(sql_stmt, con=psyconn)


    provinces = {'Hà Nội': ['Hà Nội', 'Sóc Sơn', 'Nam Từ Liêm', 'Ba Vì', 'Đan Phượng', 'Ha Noi', 'TP HN', 'Thanh pho Ha Noi', 'Hà Nôi'],
    'Hà Tây': ['Hà Tây'],
    'Vĩnh Phúc': ['Vĩnh Phúc', 'Vĩnh Tường'],
    'Bắc Ninh': ['Bắc Ninh'],
    'Quảng Ninh': ['Quảng Ninh', 'Quảng Ninh'],
    'Hải Dương': ['Hải Dương'],
    'Hải Phòng': ['Hải Phòng', 'Thành phố Hải Phòng'],
    'Hưng Yên': ['Hưng Yên'],
    'Thái Bình': ['Thái Bình'],
    'Hà Nam': ['Hà Nam'],
    'Nam Định': ['Nam Định'],
    'Ninh Bình': ['Ninh Bình', 'Nình Bình'],
    'Hà Giang': ['Hà Giang'],
    'Cao Bằng': ['Cao Bằng'],
    'Bắc Kạn': ['Bắc Kạn'],
    'Tuyên Quang': ['Tuyên Quang'],
    'Lào Cai': ['Lào Cai'],
    'Yên Bái': ['Yên Bái'],
    'Thái Nguyên': ['Thái Nguyên', 'Tinh Thai Nguyen'],
    'Lạng Sơn': ['Lạng Sơn'],
    'Bắc Giang': ['Bắc Giang'],
    'Phú Thọ': ['Phú Thọ'],
    'Điện Biên': ['Điện Biên'],
    'Lai Châu': ['Lai Châu'],
    'Sơn La': ['Sơn La'],
    'Hòa Bình': ['Hòa Bình'],
    'Thanh Hóa': ['Thanh Hóa', 'Thanh Hoá', 'Thanh Hóa'],
    'Nghệ An': ['Nghệ An', 'Nghệ An', 'Nghê An'],
    'Hà Tĩnh': ['Hà Tĩnh', 'Hà Tỉnh'],
    'Quảng Bình': ['Quảng Bình'],
    'Quảng Trị': ['Quảng Trị'],
    'Thừa Thiên Huế': ['Thừa Thiên Huế'],
    'Huế': ['Huế', 'Huế', 'huế'],
    'Đà Nẵng': ['Đà Nẵng', 'Đà Nẵng'],
    'Quảng Nam': ['Quảng Nam'],
    'Quảng Ngãi': ['Quảng Ngãi', 'Quảng Ngãi'],
    'Bình Định': ['Bình Định'],
    'Phú Yên': ['Phú Yên'],
    'Khánh Hòa': ['Khánh Hòa'],
    'Ninh Thuận': ['Ninh Thuận'],
    'Bình Thuận': ['Bình Thuận'],
    'Kon Tum': ['Kon Tum'],
    'Gia Lai': ['Gia Lai'],
    'Đắk Lắk': ['Đắk Lắk'],
    'Đắk Nông': ['Đắk Nông'],
    'Lâm Đồng': ['Lâm Đồng'],
    'Bình Phước': ['Bình Phước'],
    'Tây Ninh': ['Tây Ninh'],
    'Bình Dương': ['Bình Dương', 'Bình Dương'],
    'Đồng Nai': ['Đồng Nai'],
    'Bà Rịa - Vũng Tàu': ['Bà Rịa - Vũng Tàu'],
    'TP Hồ Chí Minh': ['Hồ Chí Minh', 'HCM'],
    'Long An': ['Long An'],
    'Tiền Giang': ['Tiền Giang'],
    'Bến Tre': ['Bến Tre'],
    'Trà Vinh': ['Trà Vinh'],
    'Vĩnh Long': ['Vĩnh Long'],
    'Đồng Tháp': ['Đồng Tháp'],
    'An Giang': ['An Giang'],
    'Kiên Giang': ['Kiên Giang'],
    'Cần Thơ': ['Cần Thơ'],
    'Hậu Giang': ['Hậu Giang'],
    'Sóc Trăng': ['Sóc Trăng'],
    'Bạc Liêu': ['Bạc Liêu'],
    'Cà Mau': ['Cà Mau']}


    replace_dict = {
        alias: province
        for province, aliases in provinces.items()
        for alias in aliases
    }

    pattern = f".*({'|'.join(re.escape(p) for p in replace_dict)})"

    df["extracted_city"] = df["location_address"].str.extract(
        pattern,
        flags=re.IGNORECASE
    )[0]

    df["extracted_city"] = df["extracted_city"].replace(
        replace_dict
    )
    df.to_excel("test.xlsx")
    

def write_to_template(template_path, df, columns_mapping:dict, startrow):

    wb = load_workbook(template_path)
    ws = wb["Sheet1"]

    start_row = startrow

    ws.delete_rows(start_row, ws.max_row - 1)

    for column, excel_column in columns_mapping.items():
        for row_idx, value in enumerate(df[column], start=start_row):
            ws[f"{excel_column}{row_idx}"] = value

    wb.save(template_path)
    return

def write_customer_template():
    columns_mapping = {
        "storerkey": "A",
        "company": "B",
        "groupcode": "C",
        "address1": "D",
        "shipcode": "H",
        "destcode": "I",
        "destname": "J",
        "address": "K",
        "ward": "N",
        "district": "O",
        "city": "P"
    }

    df = fetch_data(sql=SQLS_STMT_PATH / "get_wms_customer_template.sql")
    write_to_template(template_path=TEMPALTE_PATH / "customer_template.xlsx", df=df, columns_mapping=columns_mapping, startrow=3)

def write_customergroup_template():
    columns_mapping = {
        "groupcode": "A",
        "groupname": "B"
    }
    df = fetch_data(sql=SQLS_STMT_PATH / "get_wms_customergroup_template.sql")
    write_to_template(template_path=TEMPALTE_PATH / "customer_group_template.xlsx", df=df, columns_mapping=columns_mapping, startrow=2)

def main():
    create_path(path_to_check=[UD_FILE_PATH, UD_SAP_PATH])
    choice = questionary.select(
        "Chọn tiến trình",
        choices=[
            questionary.Choice("Lấy dữ liệu từ SAP", value=update_from_sap_file),
            questionary.Choice("Lấy dữ liệu từ file", value=update_from_file),
            questionary.Choice("Lọc dữ liệu tỉnh thành", value=batch_create_terrirory),
            questionary.Choice("In template khách hàng", value=write_customer_template),
            questionary.Choice("In template nhóm khách hàng", value=write_customergroup_template)
        ]
    ).ask()

    if choice:
        choice()

main()