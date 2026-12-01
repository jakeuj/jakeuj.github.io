# Azure Static Web Apps 的路由與部署設定

部署後從首頁能進入某個畫面，直接開啟同一個網址卻回 404，可以先檢查建置產物裡的 `staticwebapp.config.json`。有前端建置步驟時，設定檔應出現在輸出目錄的根層。

`routes` 會依順序比對請求，第一個符合的規則生效。單頁應用使用 `navigationFallback` 時，可以先測三個網址：可直接開啟的前端路徑、確實存在的靜態檔案，以及故意輸錯檔名的資源；最後一種若回傳首頁 HTML，瀏覽器可能會把它顯示成 JavaScript 或樣式載入錯誤。

- [在 Azure DevOps 部署開發分支](使用-Azure-DevOps-發佈-Azure-Static-Web-Apps-開發分支.md)
- [限制站台可接受的來源 IP](Azure-Static-Web-Apps-設定-IP-限制.md)
- [Microsoft Learn 的設定檔說明](https://learn.microsoft.com/zh-tw/azure/static-web-apps/configuration)
