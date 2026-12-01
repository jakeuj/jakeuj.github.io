# Azure App Service 部署 FastAPI 的 Startup Command 設定

<web-summary>以 src/main.py 為例，設定 Azure App Service for Linux 的 FastAPI 啟動命令，並從記錄區分匯入失敗與監聽問題。</web-summary>

> 首次發表：2023-05-30

我的專案把 FastAPI 的 `app` 寫在 `src/main.py`。App Service 啟動時若從儲存庫根目錄匯入 `main:app`，Python 會在錯的地方找模組。對這個檔案配置，可以把應用程式目錄明確傳給 Uvicorn。

```bash
python -m uvicorn main:app --app-dir src --host 0.0.0.0 --port 8000
```

將這行設為 Linux 內建 Python 環境的啟動命令，並確認部署相依清單包含 `fastapi` 與 `uvicorn`。若專案的套件路徑或平台設定的監聽埠不同，兩處都要跟著調整。當記錄出現模組匯入錯誤，先查部署產物的目錄與 Python 物件名稱；若已出現伺服器啟動訊息但網站無法回應，再查監聽位址、埠與平台記錄。

[Microsoft Learn 的 Python Web App 部署教學](https://learn.microsoft.com/en-us/azure/app-service/quickstart-python) · [原筆記參考的 TutLinks 部署文章](https://tutlinks.com/deploy-fastapi-on-azure/)
