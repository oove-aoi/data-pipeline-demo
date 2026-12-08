# 負責 PostgreSQL 寫入與錯誤處理
import pandas as pd
from sqlalchemy import create_engine, text

import pandas as pd
from sqlalchemy import create_engine, text


def save_rates_to_postgres(
    csv_file_path: str,
    db_url: str = "postgresql://admin:admin_password@localhost:5432/pipeline_db",
) -> None:
    engine = create_engine(db_url)

    create_table_sql = """
    CREATE TABLE IF NOT EXISTS raw_exchange_rates (
        id SERIAL PRIMARY KEY,
        currency VARCHAR(10) NOT NULL,
        cash_buying NUMERIC(10, 4),
        spot_buying NUMERIC(10, 4),
        cash_selling NUMERIC(10, 4),
        spot_selling NUMERIC(10, 4),
        fetched_at TIMESTAMP NOT NULL
    );
    """

    try:
        with engine.begin() as conn:
            conn.execute(text(create_table_sql))

        df = pd.read_csv(csv_file_path)

        # 【關鍵修正】將字串轉回標準 datetime 物件，符合 PostgreSQL 的 TIMESTAMP 型別
        df["fetched_at"] = pd.to_datetime(df["fetched_at"])

        df.to_sql(
            name="raw_exchange_rates",
            con=engine,
            if_exists="append",
            index=False,
            method="multi",
            chunksize=100,
        )
        print(f"[Success] 成功將 {len(df)} 筆匯率資料寫入 PostgreSQL")

    except Exception as e:
        print(f"[Error] 資料庫寫入失敗: {e}")
        raise