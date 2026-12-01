# CsvHelper 略過檔頭說明，找到真正的 CSV 標頭

<web-summary>以 CsvHelper 33.1 實測辨認欄名、處理引號內逗號，並逐筆讀取資料。</web-summary>

> 首次發表：2022-03-11

舊紀錄檔開頭有幾行人看的說明，真正的 CSV 在後面。若用 RawRecord.Contains 找欄名，說明文字裡只要提到同一串欄名就會誤判。我改為檢查剖析後的欄位數量與欄名，再告知 CsvHelper 目前這筆才是標頭。

```csharp
using System.Globalization;
using CsvHelper;

using var reader = File.OpenText(path);
using var csv = new CsvReader(reader, CultureInfo.InvariantCulture);
var foundHeader = false;
while (csv.Read())
{
    if (csv.Parser.Count == 2 && csv.GetField(0) == "Id" && csv.GetField(1) == "Name")
    {
        csv.ReadHeader();
        foundHeader = true;
        break;
    }
}
if (!foundHeader) throw new InvalidDataException("缺少 Id,Name 標頭");

while (csv.Read())
{
    var id = csv.GetField<int>("Id");
    var name = csv.GetField("Name");
    Console.WriteLine($"{id}={name}");
}
```

以 .NET 10、CsvHelper 33.1.0 測試，前置說明含 `欄名提示：Id,Name` 時會繼續搜尋；遇到真正的 `Id,Name` 才採用。資料列 `1,"筆,記"` 讀到的名稱保留逗號。整個流程逐筆消耗 reader，適合不必一次把所有資料留在記憶體的工作。

這個寫法假設前置說明也能按 CSV 規則讀成紀錄。若供應商給的是任意純文字、可能含未閉合引號，先按其檔案格式定義處理前置區段，再讓 CsvHelper 接手。若需映射為物件，可在讀資料前用 `csv.Context.RegisterClassMap` 設定映射。

[CsvHelper 官方範例](https://joshclose.github.io/CsvHelper/examples/reading/reading-by-hand/)
