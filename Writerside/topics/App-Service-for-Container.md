# App Service for Container

<web-summary>先記下部署的映像名稱和標籤，確認 App Service 有權向登錄取用該映像。</web-summary>

更新日期：2026-12-01

## 區分映像下載失敗與容器啟動失敗

先記下部署的映像名稱和標籤，確認 App Service 有權向登錄取用該映像。若記錄已顯示下載完成，下一步才查啟動命令、程序正在監聽的埠和應用程式日誌。

控制台或部署工作顯示成功後，仍應從正式入口呼叫一條已知路徑。若要比對兩次部署，保留能對應映像內容的版本資訊，避免同一標籤後來指到別的版本。 [官方參考：Microsoft 的 App Service 自訂容器文件](https://learn.microsoft.com/en-us/azure/app-service/configure-custom-container)

接續閱讀：[一般 App Service 的部署診斷](Azure-App-Service-Deploy.md)。


建立 App service for Container 的時候，部署裡面選不到 Github Actions

所以這邊筆記下從 Github Actions 部署到 Azure App Service for Container 的步驟。

## 官方文件

[how-cicd-works-with-github-actions](https://learn.microsoft.com/zh-tw/azure/app-service/deploy-ci-cd-custom-container?tabs=acr&pivots=container-linux#how-cicd-works-with-github-actions)

## 建立 Azure Container Registry

登入 Azure Portal，搜尋 `Container Registry` 來建立 ACR。

![acr-bar.png](acr-bar.png){style="block"}

建立好後可以啟用管理使用者

![acr-mgr.png](acr-mgr.png){style="block"}

需要時可以用這組帳號密碼來連到 ACR
[Docker-Registry-settings](Docker-Registry-settings.md)

另外可以到識別裡面啟用系統指派的受控識別

![acr-identity.png](acr-identity.png){style="block"}

這樣就可以在 Github Actions 中使用這個識別來推送鏡像

## 建立 Azure App Service for Container

登入 Azure Portal，搜尋 `App Service` 來建立 App Service for Container。

![aas-container.png](aas-container.png){style="block"}

在容器選擇部分沒有 Github 相關選項，所以先選快速入門

![container.png](container.png){style="block"}

建好之後再來到部署中心，選擇 Github Actions

![github-action.png](github-action.png){style="block"}

Registry 選擇剛剛建立的 ACR，如果有警告應該是要回去 ACR 設定管理帳號或識別之類的

- 啟動命令

```
gunicorn -k uvicorn.workers.UvicornWorker -w 4 -b 0.0.0.0:3100 main:app --chdir src
```

-k uvicorn.workers.UvicornWorker 指定了使用 Uvicorn 工作者，

-w 4 表示使用 4 個工作者，

-b 0.0.0.0:3100 指定綁定的地址和端口，

main:app 是您的 FastAPI 應用所在的模組和應用實例名，

--chdir src 表示是 main.py 所在目錄位於 src 資料夾下。

寫錯可能會遇到錯誤

```
TypeError: FastAPI.__call__() missing 1 required positional argument: 'send'
```

這種情況通常發生在使用 Gunicorn 部署 FastAPI 應用時，

因為 Gunicorn 預設使用的是 WSGI 工作者，而 FastAPI 是一個 ASGI 應用，

兩者在處理請求時有一些差異。您需要確保 Gunicorn 使用適當的工作者來處理 ASGI 應用。

### Log

如果有需要可以設定 Log

[where-can-i-find-docker-container-logs-for-azure-app-service](https://stackoverflow.com/questions/52245077/where-can-i-find-docker-container-logs-for-azure-app-service)

## Github Actions

到 Github repo 裡的 Action 應該就會看到部署的流程

![git-act.png](git-act.png){style="block"}

## Jetbrains IDEs

如果是用 Jetbrains IDEs 的話，推送後可以看到 Action 狀態

![push-act.png](push-act.png){style="block"}

## 結果

最後打開 Azure App Service for Container 的 URL 就可以看到部署的網站

![wel-az.png](wel-az.png){style="block"}

## 參照

[msdocs-python-fastapi-webapp-quickstart](https://github.com/jakeuj/msdocs-python-fastapi-webapp-quickstart)
