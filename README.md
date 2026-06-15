# 永續書橋 Sustainable Bridge

校園二手教材借閱與交流平台，使用 Django、SQL Server、Bootstrap 建置。

## 本機啟動

```powershell
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py migrate
python manage.py createsuperuser
python manage.py seed_demo
python manage.py runserver
```

開啟 `http://127.0.0.1:8000/`。展示資料帳號為 `owner`、`student`，密碼皆為 `Demo12345!`。

## SQL Server 設定

1. 在 SSMS 建立空白資料庫 `SustainableBridge`。
2. 確認已安裝 Microsoft ODBC Driver 18 for SQL Server。
3. 複製 `.env.example` 為 `.env`，依本機 SQL Server instance 調整 `DB_HOST`。
4. Windows 驗證維持空白的 `DB_USER`、`DB_PASSWORD`；SQL 驗證則填入帳密並移除 `Trusted_Connection=yes`。
5. 執行 `python scripts/setup_sqlserver.py` 建立資料庫。
6. 執行 `python manage.py migrate` 建立資料表。

若只需快速開發或執行測試，把 `.env` 的 `USE_SQL_SERVER` 設為 `0`，系統會改用 SQLite。

## 功能模組

- 會員註冊、學號與信箱唯一驗證、會員等級
- 書籍上架、書況照片、課程分類與複合搜尋
- 交易鎖定的直接借閱、歸還、逾期顯示與借閱通知
- 全站留言板、書籍留言、平面回覆及作者權限
- 客服問題回報與 Django 管理後台
- 熱門書籍、活躍會員、流通量與估計減碳統計

## 測試

```powershell
python manage.py test
```
