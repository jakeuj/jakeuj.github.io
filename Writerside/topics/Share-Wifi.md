# Windows 11 行動熱點分享 LAN 網路給手機

<web-summary>Windows 11 筆電透過行動熱點把乙太網路分享成 Wi-Fi，並說明防火牆、192.168.137.1 與 Vite/Vue 測試服務需要 listen 的設定。</web-summary>

更新日期：2026-12-01

## 手機連上 Windows 熱點卻打不開開發網站

先把手機接上這台電腦建立的熱點，再從開發伺服器的啟動輸出找出區域網路位址與連接埠。用電腦本身開啟該位址後，才從手機測試同一個網址。只在桌面打開 localhost，驗證的是另一條路徑。

防火牆規則應限縮在測試用的介面、來源與連接埠。若開發伺服器會自動改用下一個可用埠，請以實際輸出為準。 [官方參考：Vite 開發伺服器設定](https://vite.dev/config/server-options)

接續閱讀：[Windows 上的 Node.js 環境](Node-js.md)。


Windows 11 筆記型電腦可以通過 LAN 取得 IP 地址後，再使用 Wi-Fi 網卡作為 AP（接入點）來分享網絡給手機。

![wifi.png](wifi.png){style="block"}

## 行動熱點

以下是具體步驟：

1. **確保網絡連接正常**：
    - 使用網路線將筆記型電腦連接到路由器，確保已經成功取得 LAN IP 並且能正常上網。

2. **設置行動熱點**：
    - 打開 `設定`（Settings）。
    - 選擇 `網路與網際網路`（Network & Internet）。
    - 點擊 `行動熱點`（Mobile hotspot）。
    - 在 `共用我的網際網路連線`（Share my Internet connection from）下拉選單中，選擇 `乙太網路`（Ethernet）。
    - 開啟 `共用我的網際網路連線與其他裝置`（Share my Internet connection with other devices）開關。
    - 在 `行動熱點` 設定中，可以設定網絡名稱（Network name）和密碼（Network password）。

3. **配置 Wi-Fi 網卡**：
    - 在 `行動熱點`（Mobile hotspot）設置頁面下，點擊 `編輯`（Edit），可以自定義 SSID（網絡名稱）和密碼，這些資訊需要在手機連接 Wi-Fi 時使用。

4. **連接手機**：
    - 開啟手機的 Wi-Fi 設定，搜尋並連接剛剛設置的行動熱點，輸入設定好的密碼即可。

通過這些步驟，您就可以將筆記型電腦上的網絡通過 Wi-Fi 共享給手機使用。如有任何問題，請隨時告知。

## 防火牆

用 Windows 的進階防火牆設定核對開發伺服器的輸入規則。範圍以測試熱點上的裝置與實際監聽埠為準，完成測試後可移除暫時規則。

## 連線

主機 IP 預設為 192.168.137.1，手機連接後可以在手機瀏覽器中輸入這個 IP 來訪問主機。

請確保服務有 Listen 192.168.137.1 的設定，以便手機能夠正常訪問。

## Vue

```Shell
yarn dev --host
yarn run v1.22.22
$ vite --host

  VITE v5.3.3  ready in 1201 ms

  ➜  Local:   http://localhost:5173/
  ➜  Network: http://192.168.137.1:5173/
  ➜  press h + enter to show help
```

## 結論

祝大家與 IT 同仁更緊密連接，共同進步！
