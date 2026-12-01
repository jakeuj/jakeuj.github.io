# ABP Studio 專案建立與 Docker 相依設定筆記

<web-summary>整理 ABP Studio 建立專案前的 .NET、Node、Yarn、Docker 需求，以及 Redis docker network、Rider PowerShell、WireGuard 與安裝注意事項。</web-summary>

更新日期：2026-12-01

## 建立 ABP 專案後，先確認哪個程序沒有起來

把環境分成三部分：IDE 建置的 .NET 程序、前端工具，以及資料庫或 Redis 等相依服務。先從產生的方案確認實際使用哪些，再個別查看其啟動記錄。

例如資料遷移成功，並不代表身分驗證站台也能連上快取。先找第一個失敗程序的連線目的地，再判斷位址是由作業系統還是容器網路解析。原紀錄中的 Node.js 版號只對應當時的模板。 [官方參考：ABP Studio 文件](https://abp.io/docs/latest/studio)

接續閱讀：[按啟動專案核對設定](ABP-App-Settings.md)。


ABP 最近整了一個圖形化介面工具箱，叫做 [ABP Studio](https://abp.io/studio)，可以用來快速建立專案、模組、頁面、服務等等。

## 需求

- [Rider](https://www.jetbrains.com/rider/download/#section=windows) / Visual Studio 2022 (v17.3+) for Windows / Visual Studio for Mac. 1
- [.NET 8.0+](https://dotnet.microsoft.com/zh-tw/download/dotnet/8.0)
- [Node](Node-js.md) v18 or v16
- [Yarn v1.20+](https://classic.yarnpkg.com/lang/en/docs/install/#windows-stable) (not v2) 2 or npm v6+ (already installed with Node)
- [Docker](https://docs.docker.com/get-started/get-docker/)

以上需求沒有達成則會導致建立專案缺東西，比如無法用 Yarn 安裝 js lib，無法建立 Redis 服務...等等

## Redis

用 Studio 建立專案會自動使用 Docker 執行 Redis 並建立 network，所以不用自己跑 docker run redis 相關指令來起 Redis 服務

```Shell
docker network create abpsolution6 --label=abpsolution6
docker-compose -f docker-compose.infrastructure.yml up -d
exit $LASTEXITCODE
```

前提是有先把 Docker Engine 跑起來，以 Windows 來說就是開機要先打開 Docker Desktop

如果自己建立 redis container，會導致 Studio 的 docker 相依性作業失敗 (無法建立同名容器 `Redis`)

這可能是為了使用 K8S，所以 Studio 會用一個 ps1 腳本來自動建立 Redis 容器與網路

如果沒有用 Business 版本以上，自己 docker run redis 也是可以的 (記得 -p 6379:6379 開放訪問 Redis Server)

或是把 redis container 與 network 刪除，再用 Studio 執行方案內的 docker-dependencies 項目

![docker-rm-net.png](docker-rm-net.png){style="block"}

## network

在您的 docker-compose.infrastructure.yml 文件中，abpsolution6 網路被設置為 external: true，
這表示這個網路是外部創建的，而不是由該 Docker Compose 文件自動管理。

因此，當您執行 docker-compose -f docker-compose.infrastructure.yml down 時，Docker Compose 不會移除這個網路，
因為它認為這個網路是由外部系統或手動創建並管理的，而不是屬於這個 Docker Compose 場景的一部分。

手動移除網路: 您可以在執行 docker-compose down 後手動移除該網路，命令如下：

```Shell
docker network list
docker network rm abpsolution6
```

## Rider

Rider 可以加入 PowerShell 腳本，用來執行 docker-compose.infrastructure.yml

![rider-ps1.png](rider-ps1.png){style="block"}

## Node.js

ABP Studio 需要 Node.js 版本為 v18 或 v16

```Shell
# 安装 fnm (快速 Node 管理器)
winget install Schniz.fnm
# 配置 fnm 环境
fnm env --use-on-cd | Out-String | Invoke-Expression
# 下载并安装 Node.js
fnm use --install-if-missing 18
# 验证环境中是否存在正确的 Node.js 版本
node -v # 应该打印 `v18.20.5`
# 验证环境中是否存在正确的 npm 版本
npm -v # 应该打印 `10.8.2`
```

- 單一版本：僅需一個版本可以直接從 [Node.js 官方](https://nodejs.org/zh-cn/download/prebuilt-installer) 下載安裝

![nodejs18.png](nodejs18.png){style="block"}

- 多版本切換：有其他專案會用到不同版本可以使用 NVM，可以參考此篇筆記 [Vue](Vue.md)

![nvm18.png](nvm18.png){style="block"}

## WireGuard (選擇性)

WireGuard 是一個快速、現代、安全的 VPN 協議，可以用來連接到公司內部網路，或是在公共網路上保護隱私。

ABP Studio 需要 WireGuard 來執行 Kubernetes 作業

[WireGuard 官方下載](https://www.wireguard.com/install/#windows-7-81-10-11-2008r2-2012r2-2016-2019-2022)

## Docker (選擇性)

ABP Studio 需要 Docker 來執行 Kubernetes 作業。

[Docker 安裝](https://docs.docker.com/get-docker/)

## 安裝

從 ABP 官方網站下載 [ABP Studio](https://abp.io/studio)

![abp-studio-download-page](https://raw.githubusercontent.com/abpframework/abp/rel-8.2/docs/en/studio/images/abp-studio-download-page.png)

## 登入

安裝 ABP Studio 後，您可登錄以訪問所有功能。要登錄，請遵循以下步驟：

1. **Launch ABP Studio:** Open ABP Studio on your desktop.

2. **Login Credentials:** 當提示時輸入您的 [abp.io](https://abp.io/) 登錄憑證。

## 更改 UI 主題

ABP Studio 允許您根據您的偏好自訂使用者介面主題。您可更改 UI 主題，如下圖所示：

![preference-theme-change](https://raw.githubusercontent.com/abpframework/abp/rel-8.2/docs/en/studio/images/preference-theme-change.png)

## 升級

ABP Studio 在背景中定期檢查更新，當ABP Studio的新版本可用時，將通過模態通知您。
該模態將提示您更新至最新版本，如下所示：

![new-version-available-window](https://raw.githubusercontent.com/abpframework/abp/rel-8.2/docs/en/studio/images/new-version-available-window.png)

當您看到 "New Version Available "視窗時，請按照以下步驟無縫升級 ABP Studio：

1. 單擊模態視窗中的 "OK "按鈕啟動新版本下載。
2. 進度指示器將顯示下載狀態。
3. 下載完成後，會出現新的模組，並顯示「安裝和重新啟動」按鈕。
4. 按一下「安裝並重新啟動」按鈕以完成安裝程序。

## Docker Dependencies

啟動時會建立 Redis，停止時會移除 Redis

```
2024/8/16 下午 02:22:10  [Information] ./up.ps1 exited with code: 0
2024/8/16 下午 02:22:10  [Information] time="2024-08-16T14:22:08+08:00"
    level=warning msg="D:\\repos\\AbpSolution8\\etc\\docker\\
    docker-compose.infrastructure.yml: 
        the attribute `version` is obsolete, it will be ignored, 
        please remove it to avoid potential confusion"
 Container redis  Creating
 Container redis  Created
 Container redis  Starting
 Container redis  Started

2024/8/16 下午 02:22:10  [Information] 4f5a3273127e7ff341a965fa72435c446

2024/8/16 下午 04:32:17  [Information] ./down.ps1 exited with code: 0
2024/8/16 下午 04:32:17  [Information] time="2024-08-16T16:32:15+08:00"
    level=warning msg="D:\\repos\\AbpSolution8\\etc\\docker\\
    docker-compose.infrastructure.yml: 
        the attribute `version` is obsolete, it will be ignored, 
        please remove it to avoid potential confusion"
 Container redis  Stopping
 Container redis  Stopped
 Container redis  Removing
 Container redis  Removed
```

## 結果

- 工具箱：用來建立與執行方案

![abp-studio-rider.png](abp-studio-rider.png){style="block"}

- Docker-Dependencies：用來建立 Redis 服務

![abp-docker.png](abp-docker.png){style="block"}

- Auth Server：用來建立身分驗證服務

![abp-auth.png](abp-auth.png){style="block"}

- Swagger：用來建立 API 文件

![abp-swagger](abp-swagger.png){style="block"}

- Blazor WebApp：提供管理介面，例如使用者、角色、權限、OpenId(OAuth)、設定(類似 appsettings.json)、多語言、審計(登入紀錄)...等等

![abp-blazor.png](abp-blazor.png){style="block"}
