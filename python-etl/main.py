# 主程式入口與排程控制
import logging
import os
from db_handler import save_rates_to_postgres
from extractor import fetch_and_clean_exchange_rate
from uploader import upload_to_sftp

logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_etl_pipeline():
    logging.info("=== 開始執行台灣銀行匯率 ETL 管線 ===")

    try:
        # 1. 抓取與清洗台銀匯率
        csv_file_path = fetch_and_clean_exchange_rate(output_dir="./data")

        # 2. 上傳至本地 Docker SFTP 並歸檔
        upload_to_sftp(
            local_file_path=csv_file_path,
            host="localhost",
            port=2222,
            username="demo_user",
            password="demo_pass",
            remote_dir="/upload",
            archive_dir="./archive",
        )

        # 3. 讀取歸檔後的 CSV 寫入 PostgreSQL
        filename = os.path.basename(csv_file_path)
        archived_file_path = os.path.join("./archive", filename)

        db_connection_url = (
            "postgresql://admin:admin_password@localhost:5432/pipeline_db"
        )
        save_rates_to_postgres(
            csv_file_path=archived_file_path, db_url=db_connection_url
        )

        logging.info("=== ETL 管線全數執行成功！ ===")

    except Exception as e:
        logging.error(f"ETL 管線執行中斷，發生錯誤: {e}")


if __name__ == "__main__":
    run_etl_pipeline()