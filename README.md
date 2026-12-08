# Data Sync Platform

## 專案介紹

使用 Java Spring Boot 與 Python 建立的資料同步平台。

透過 Python 擷取外部資料，
由 Java 管理資料處理及排程，
並將資料儲存至 PostgreSQL。

## 技術架構

- Java 21
- Spring Boot
- Python
- PostgreSQL
- Docker
- Docker Compose
- SFTP

## 系統架構

待補充架構圖。

## 專案目錄

- backend：Java API 服務
- crawler：Python 資料擷取
- docker：Docker 相關設定
- docs：系統文件

## 環境需求

- Docker
- Docker Compose

## 啟動方式

1. Clone Repository
2. 複製 `.env.example` 並建立 `.env`
3. 執行 Docker Compose

```bash
docker compose up -d --build
