# Rider 字型改在哪裡：編輯器、介面與配色方案

<web-summary>分辨 Rider 的編輯器與介面字型，並用同一段中英文測試字重、備援字體及行距。</web-summary>

> 首次發表：2019-06-14

工具列的字變大了，程式碼卻一樣小，通常是改到 IDE 介面字型。先在 Settings 搜尋 Font，再按想調整的位置檢查。此機安裝 Rider 2026.3.0.2；下列路徑依 JetBrains 文件整理，附圖為 2019 年舊版畫面。

| 想改的位置 | 從哪裡開始 |
| --- | --- |
| 程式碼編輯區 | Editor → Font，選主要字型、大小與行高。 |
| 只有某個配色方案不生效 | Editor → Color Scheme → Color Scheme Font，檢查該方案是否覆寫預設字型。 |
| 選單、工具視窗 | Appearance & Behavior → Appearance，檢查介面字型。 |
| 執行輸出 | 到 Editor → Color Scheme 檢查 Console Font；內嵌 Terminal 還要核對目前版本的 Terminal 設定。 |

![JetBrains Rider Change Fonts](dotblogs-a11f62eb-1560527792_04746.png)

我會用同一段含 `0O 1l => 資料` 的程式碼比較。若同樣字級在 Rider 和 Visual Studio 看起來不同，先確認實際用到的字型、縮放比例及中文備援，再調整行距。Visual Studio 可在 Fonts and Colors 選 Text Editor，避免連輸出視窗一起改。不同 IDE 的字型清單與縮放設定各自保存。

[Rider 字型設定](https://www.jetbrains.com/help/rider/Settings_Editor_Font.html) · [Visual Studio 字型與色彩](https://learn.microsoft.com/en-us/visualstudio/ide/reference/fonts-and-colors-environment-options-dialog-box) · [思源字型的選擇](https://jakeuj.com/字型介紹-noto-思源字體-sans-serif-無襯線-serif-襯線體-mono-等寬.html)
