# 思源字體怎麼選：繁體中文字形、等寬字與網頁備援

<web-summary>用一行中英混排區分 Sans、Serif、Mono 與 TC 字形，並說明桌面 TTC 與網頁 WOFF2 的選擇。</web-summary>

> 首次發表：2019-04-10

在 IDE 選了「思源」以後，若程式碼裡的英文字母仍然對不齊，先看選到的是哪個家族。黑體 Sans 與明體 Serif 描述筆畫風格；Mono 描述字元寬度。同一個字體家族還可能有 TC、JP 等地區版本，遇到共用 Unicode 碼位時，所用字形會影響繁體中文閱讀。

## 用兩行字驗證 {id="type-sample"}

第一行輸入 `iiii WWWW 0000`，用編輯器的欄位位置比較三組各四個字元是否等寬。第二行放「骨、直、令」並指定 `zh-Hant-TW`，確認瀏覽器實際使用的字體與字形。英數等寬的字體若缺中文字形，瀏覽器仍會從備援家族取字。

在這台 Mac 讀取已安裝檔案的字型名稱表，`SourceHanMono.ttc` 有 70 個字型面，包含 1.002 的 TC 字型；`SourceHanSans.ttc` 有 45 個字型面，包含 2.004 的 TC 字型。這是兩個本機集合檔的結果。2026-12-01 查 Noto CJK 的發行頁，Sans 與 Serif 分別列為 2.004 與 2.003，下載時要分家族看版號。

## 網頁如何指定 {id="web-fallback"}

若網站自行提供可變字重的 WOFF2，可以為該檔案取一個 CSS 家族名稱，再依序列出桌面字體與通用備援。範例路徑要換成網站實際部署的檔案，字重範圍也要符合字型本身。

```css
@font-face {
  font-family: "Site Sans TC";
  src: url("/fonts/site-sans-tc.woff2") format("woff2");
  font-weight: 100 900;
  font-display: swap;
}
body { font-family: "Site Sans TC", "Noto Sans CJK TC", sans-serif; }
code { font-family: "Source Han Mono TC", monospace; }
```

重新載入後在瀏覽器開發工具檢查字型請求和實際繪製用的字體。單一固定字重的檔案只宣告其真實字重。發佈字檔時一併檢查該套件的授權與授權文件。

[Noto CJK 發行頁](https://github.com/notofonts/noto-cjk/releases) · [Adobe 思源黑體](https://github.com/adobe-fonts/source-han-sans) · [Adobe 思源等寬](https://github.com/adobe-fonts/source-han-mono)
