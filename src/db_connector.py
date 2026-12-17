import pandas as pd
from sqlalchemy import create_engine

def db_import(df: pd.DataFrame, tablename, schemaname):
    con_string = r"postgresql+psycopg2://postgres:daesang2026@10.15.7.59/daesang_db_main"
    engine = create_engine(con_string)
    with engine.connect() as conn:
        df.to_sql(
            name = tablename,
            schema = schemaname,
            if_exists= "replace",
            con=conn,
            index="false"
        )