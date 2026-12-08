from datetime import datetime
import os
import pandas as pd
from playwright.sync_api import sync_playwright


def fetch_and_clean_exchange_rate(output_dir: str = "./data") -> str:
    page_url = "https://" + "rate." + "bot.com.tw" + "/xrt?Lang=zh-TW"


    with sync_playwright() as p:
        # 啟動無頭瀏覽器
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(accept_downloads=True)
        page = context.new_page()

        # 1. 進入台銀牌告匯率主頁，等待 JS 驗證自動完成並載入匯率表格
        page.goto(page_url, wait_until="networkidle", timeout=30000)

        # 2. 監聽下載事件並點擊「下載 CSV」按鈕
        with page.expect_download() as download_info:
            page.locator('a[href*="flcsv"]').first.click()

        download = download_info.value
        temp_csv_path = download.path()

        # 3. 用 pandas 讀取瀏覽器實際下載下來的 CSV
        df = pd.read_csv(temp_csv_path, index_col=False, encoding="utf-8-sig")
        browser.close()

    # 4. 清理表頭並取出核心欄位（幣別、現金買入、即期買入、現金賣出、即期賣出）
    df.columns = df.columns.str.strip().str.replace("\ufeff", "", regex=False)


    # 1. 依照你貼出的 21 欄表頭精準取值：
    # [0]幣別, [2]現金買入, [3]即期買入, [12]現金賣出, [13]即期賣出
    cleaned_df = pd.DataFrame({
        "currency": df.iloc[:, 0].astype(str).str.strip(),
        "cash_buying": df.iloc[:, 2],
        "spot_buying": df.iloc[:, 3],
        "cash_selling": df.iloc[:, 12],
        "spot_selling": df.iloc[:, 13],
    })

    # 2. 資料清洗：將 '-' 轉為 NaN 並轉成數值型別
    numeric_cols = [
        "cash_buying",
        "spot_buying",
        "cash_selling",
        "spot_selling",
    ]
    for col in numeric_cols:
        cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors="coerce")

    cleaned_df = cleaned_df.dropna(subset=numeric_cols, how="all")

    # 3. 新增統一格式的時間戳記
    now = datetime.now()
    cleaned_df["fetched_at"] = now.strftime("%Y-%m-%d %H:%M:%S")

    # 4. 匯出帶有時間戳記的 CSV
    os.makedirs(output_dir, exist_ok=True)
    date_str = now.strftime("%Y%m%d_%H%M%S")
    file_path = os.path.join(output_dir, f"exchange_rate_{date_str}.csv")

    cleaned_df.to_csv(file_path, index=False, encoding="utf-8-sig")
    print(
        f"[Success] 台銀匯率清洗完成，共 {len(cleaned_df)} 種幣別，已儲存至: {file_path}"
    )

    return file_path


if __name__ == "__main__":
    fetch_and_clean_exchange_rate()
