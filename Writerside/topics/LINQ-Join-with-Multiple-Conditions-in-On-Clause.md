# LINQ 多欄位 Join：複合鍵與 Left Join

<web-summary>用跨店重複編號的資料，實測 LINQ 查詢語法、方法語法，以及 .NET 10 的 LeftJoin。</web-summary>

> 首次發表：2021-09-01

兩家店都可能有編號 3 的商品。只依編號 join 會把甲店的訂單也配到乙店的標籤。先明確寫出「店別與編號一起相等」，再決定沒有標籤的訂單要不要保留。

```csharp
var orders = new[] { (Shop: 1, Id: 3), (Shop: 2, Id: 3), (Shop: 1, Id: 4) };
var labels = new[] { (Shop: 1, Id: 3, Name: "甲"), (Shop: 2, Id: 3, Name: "乙") };

var inner = from o in orders
            join l in labels on new { o.Shop, o.Id } equals new { l.Shop, l.Id }
            select l.Name;

var byMethod = orders.Join(labels, o => (o.Shop, o.Id), l => (l.Shop, l.Id),
    (o, l) => l.Name);
var outer = orders.LeftJoin(labels, o => (o.Shop, o.Id), l => (l.Shop, l.Id),
    (o, l) => l.Name ?? "無");
```

在 .NET 10 的記憶體集合實測，inner 得到「甲、乙」，outer 得到「甲、乙、無」。此例右方是值型別元組，沒有配對時收到預設值，Name 為 null。若右方是物件，請以 null 條件運算子處理。匿名型別鍵的屬性名稱、型別與順序都要能對應；左右名稱不同時，可指定同名屬性。

查詢資料庫時要另看提供者能翻譯的運算式。優先用可翻譯的欄位比較，在大量資料上檢查產生的 SQL、索引與執行計畫，再決定是否需要改查詢。本例的結果只驗證 LINQ to Objects。

[微軟 LINQ Join 操作](https://learn.microsoft.com/en-us/dotnet/csharp/linq/standard-query-operators/join-operations) · [原筆記參考的複合鍵討論](https://stackoverflow.com/questions/7664727/linq-join-with-multiple-conditions-in-on-clause)
