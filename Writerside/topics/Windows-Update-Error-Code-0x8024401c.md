# Windows Update 0x8024401C：從更新來源查逾時原因

<web-summary>Windows Update 回報 0x8024401C 時，先辨認裝置向 WSUS 或 Microsoft 掃描更新，再分別檢查 DNS、連接埠、Proxy 和更新記錄。</web-summary>

> 首次發表：2021-03-17

2021 年我遇到這個錯誤時，在電腦的更新原則裡看到一個公司內部的 WSUS 網址。那個主機名稱是這次排查最有用的線索。舊筆記沒有留下 DNS 查詢結果或伺服器記錄，因此無法從當年的資料判定是哪個環節逾時。

`0x8024401C` 是 Windows Update Agent 的 `WU_E_PT_HTTP_STATUS_REQUEST_TIMEOUT`，對應 HTTP 408。看到這個代碼時，先找出發生錯誤的更新掃描送往哪裡。以下查法依微軟文件整理，本次未在 Windows 實機重現。

## 找出這次掃描使用的來源 {id="scan-source"}

如果電腦由組織管理，可以先在 PowerShell 讀取傳統 WSUS 原則。這兩行只列出指定的值。

```powershell
reg query "HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate" /v WUServer
reg query "HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate\AU" /v UseWUServer
```

若看到內部網址，記下協定、主機名稱和連接埠。`UseWUServer` 為 `0x1` 是啟用傳統內部更新服務設定的線索。Windows 也能依更新類別指定掃描來源；同一部裝置的品質更新、驅動程式可能走不同服務。用 Intune 管理的裝置，請管理員核對該類別實際套用的更新原則。查不到上述登錄值時，可以直接從下一次失敗的記錄找來源。

## 把名稱解析、連線和 HTTP 回應分開查 {id="wsus-connectivity"}

1. **只有連公司網路或 VPN 才能存取 WSUS 的裝置**，先接回正常工作時使用的網路。把下面範例換成原則裡的完整網址，在發生問題的電腦執行。使用網址的實際連接埠可避免把自訂埠誤當成 443。
2. **名稱無法解析**時，和管理員確認連到的 DNS 伺服器、VPN 提供的 DNS 及內部主機名稱。若名稱已解析但 TCP 測試失敗，改查路由、防火牆規則和 WSUS 監聽的連接埠。
3. **TCP 成功但掃描仍逾時**時，記下錯誤發生的時間和更新類別，讓管理員對照 WSUS 的 IIS 記錄與 Proxy 記錄。瀏覽器能開網頁只能驗證那一次瀏覽器連線；Windows Update 還可能使用系統的 WinHTTP Proxy。

```powershell
$updateService = [uri]'https://wsus.example.com:8531'
Resolve-DnsName -Name $updateService.DnsSafeHost
Test-NetConnection -ComputerName $updateService.DnsSafeHost -Port $updateService.Port
netsh winhttp show proxy
```

若記錄顯示該類更新向 Microsoft 掃描，改查該次連線的外部端點與組織 Proxy。刪除整個 Windows Update 原則機碼會一併移除管理員下發的其他設定，也會失去原本用來診斷的線索。

## 留下能對時的記錄 {id="update-log"}

記下本機時區和按下「檢查更新」的時間。試一次後，在 PowerShell 執行 `Get-WindowsUpdateLog`，把事件追蹤資料轉成可讀的 WindowsUpdate.log。這份檔案反映產生時的資料；再次測試後要重新產生。可從失敗時間往前看，找同一次掃描的服務、網址及完整錯誤碼。

| 記錄中的錯誤碼 | 對應線索 | 接下來查什麼 |
| --- | --- | --- |
| `0x8024401C` | HTTP 408，要求逾時 | 按時間比對用戶端、Proxy 與更新服務記錄 |
| `0x8024402C` | 無法解析 Proxy 或目標主機名稱 | 確認失敗的是哪個名稱，再查 DNS |
| `0x8024401B` | HTTP 407，Proxy 要求驗證 | 請管理員核對系統服務使用 Proxy 的驗證方式 |

## 參考資料 {id="references"}

- [微軟的 Windows Update 錯誤碼對照表](https://learn.microsoft.com/en-us/windows/deployment/update/windows-update-error-reference)
- [微軟說明各更新類別如何選擇 Windows Update 或 WSUS](https://learn.microsoft.com/en-us/windows/deployment/update/wufb-wsus)
- [微軟說明 Windows Update 用戶端的 Proxy 選擇順序](https://learn.microsoft.com/en-us/troubleshoot/windows-server/installing-updates-features-roles/windows-update-client-determines-proxy-server-connect)
- [Windows Update 記錄檔與 Get-WindowsUpdateLog](https://learn.microsoft.com/en-us/windows/deployment/update/windows-update-logs)
- [2021 年舊筆記當時參考的 Windows 10 更新錯誤文章](https://blog.twtnn.com/2017/12/win-10-update-0x8024401c.html)
