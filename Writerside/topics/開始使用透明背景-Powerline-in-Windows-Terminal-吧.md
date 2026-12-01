# Windows Terminal 的透明背景與 PowerShell 提示字元

<web-summary>分開設定 Terminal 的透明度、Nerd Font 與 Oh My Posh，逐層排查方框字和提示字元。</web-summary>

> 首次發表：2021-02-01

Windows Terminal 負責畫視窗，PowerShell 負責載入提示字元，字體負責畫出符號。我的舊設定用 powerline-go；改用 Oh My Posh 時，可以保留原先的色彩配置，分三步驗證。

1. 在 Terminal 的目標 PowerShell 設定檔選「外觀」，先單獨調整透明度。若只想改這一個設定檔，就避免修改所有設定檔的預設值。
2. 安裝含圖示的 Nerd Font，重新開啟 Terminal 並在同一設定檔選擇該字體。字體名稱要用系統顯示的家族名稱。
3. 確認目前 shell 找得到 `oh-my-posh`，先在單一 PowerShell 工作階段執行下列初始化。畫面正確後才將它加到自己使用的 `$PROFILE`，避免同時初始化兩套提示字元。

```powershell
oh-my-posh init pwsh | Invoke-Expression
```

透明度以百分比表示。在設定 JSON 中，`opacity` 與 `useAcrylic` 是外觀選項；Nerd Font 則由設定檔的 `font.face` 決定。若顏色正常但圖示變成方框，先查字體。若連提示字元文字都沒有改變，請確認新分頁用的是同一個 PowerShell 與 profile。此整理依官方文件，本次未在 Windows Terminal 實機驗證。

[微軟的自訂提示字元教學](https://learn.microsoft.com/en-us/windows/terminal/tutorials/custom-prompt-setup) · [Terminal 外觀設定](https://learn.microsoft.com/en-us/windows/terminal/customize-settings/profile-appearance)
