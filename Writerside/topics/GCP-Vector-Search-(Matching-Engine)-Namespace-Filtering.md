# Google Cloud Vector Search 的命名空間篩選

> 首次發表：2023-10-31

搜尋向量最相近的文件之前，有時需要先限制這次查詢能看見哪些資料。例如文件入口同時收錄使用手冊、常見問題和發行說明，英文搜尋頁可以只回傳英文手冊或英文常見問題。

## 為什麼標籤要分組

把文件種類放在 `kind`，語言放在 `language`。假設索引有以下三筆：

| 文件 | kind | language |
| --- | --- | --- |
| A | handbook | zh |
| B | release | en |
| C | handbook | en |

查詢允許的種類是 handbook 或 faq，同時限定語言為 en。A 在語言這關被排除，B 的種類不符，所以只有 C 進入接下來的相似度比較。把語言與文件種類混放在同一個分類，便無法表達這個條件。

## 在本機核對預期篩選結果

```python
documents = [
    ("A", {"handbook"}, {"zh"}),
    ("B", {"release"}, {"en"}),
    ("C", {"handbook"}, {"en"}),
]

for name, kinds, languages in documents:
    if kinds & {"handbook", "faq"} and languages & {"en"}:
        print(name)
```

在本機執行後只輸出 C。這個例子驗證的是允許條件的交集。實際上傳時，標籤要放進向量資料的限制欄位；查詢端也要送出相同名稱的命名空間。只在應用程式的文件物件上保存標籤，服務端的索引看不到這些資料。

舊筆記沿用 Google 文件的顏色、形狀範例，以及當時的 Python 示範專案。本次改用上述小型資料集，沒有建立雲端索引。排除條件、數值限制與服務端資料格式另見 [Google 的篩選說明](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/filtering)與[輸入格式](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/vector-search/format-structure)。
