# PowerShell 輸出重新導向到檔案

<web-summary>PowerShell 用 > 覆寫檔案、用 >> 附加到檔案，並整理錯誤、警告、詳細資訊等輸出串流的重新導向寫法。</web-summary>

> 首次發表：2024-03-26

工作排程要同時保存結果與警告時，可以先決定哪個串流給下一個命令、哪個進檔案。`>` 建立或覆寫輸出檔，`>>` 在檔尾附加；指定編號只會改變那個串流的去向。

```powershell
"first" > sample.txt
"second" >> sample.txt
& { Write-Output "ok"; Write-Warning "check" } 3> warning.txt
```

在 macOS 的 PowerShell 實測，畫面上仍看到成功串流的 ok；sample.txt 依序有 first、second，warning.txt 只有 check。這樣比把所有輸出合併後再搜尋文字可靠，因為成功結果本身也可能含有「警告」二字。

若只想捕捉錯誤，可用 `2>`；要讓錯誤進入成功串流以便交給下一個命令，則用 `2>&1`。不同 PowerShell 版本及原生程式的檔案編碼或位元組處理有差異，跨版本交付應另外檢查讀檔端預期的格式。

[Microsoft Learn 的 PowerShell 重新導向規則](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_redirection) · [舊筆記參考的問答](https://stackoverflow.com/questions/35088340/what-does-do-in-powershell)
