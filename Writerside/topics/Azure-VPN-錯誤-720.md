# Azure VPN 錯誤 720

> 首次發表：2023-10-25

Windows 建立 VPN 連線時回報錯誤 720，我會先記下使用的 VPN 設定檔和發生時間，並確認同一個設定在其他裝置上的結果。若僅這台 Windows 失敗，值得檢查本機網路介面；多台同時失敗則應一併向管理員確認閘道與近期設定變動。

Microsoft 的疑難排解列有檢查介面繫結與重新安裝 WAN Miniport 驅動程式等不同情境。修復介面會影響目前連線，遠端維護前先準備其他登入方式，對照症狀再採用該情境的修復步驟。原筆記沒有留下足以判定這次故障原因的記錄。

[Microsoft Learn 的 VPN 錯誤 720 排查與修復情境](https://learn.microsoft.com/en-us/troubleshoot/windows-server/networking/troubleshoot-error-720-when-establishing-a-vpn-connection)
