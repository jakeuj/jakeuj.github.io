# 在 Writerside 共用版本與產品名稱

當安裝說明和升級指南都要顯示同一個版本號，可把版本放進專案的變數清單，再讓兩個 topic 引用同一個名稱。下一版只要修改清單，就能在預覽中一起檢查兩處。

示範語法或教學截圖常需要保留變數原名。以下分開列出全站定義、單頁定義，以及在程式區塊保留字面的寫法。

## 全域變數

v.list

```XML
<vars>
<var name="latest_version"
     instance="hi"
     value="1.8"
     type="string"
/>
</vars>
```

其中 instance 須改為自己的 instance id

## 本地變數

```XML
<var name="latest_version" value="1.8"/>
```

## 在正文保留變數引用

```Markup
%latest_version%
```

{ignore-vars="true"}

## 忽略

% 後面加上反斜線 \ 可以跳脫

![Ignore.png](Ignore.png){style="block"}

或使用 `ignore-vars="true"` 來忽略

![image.png](image.png){style="block"}

## 預覽替換結果

> We recommend switching to the version %latest%.
>
{style="note"}

## 參考

[variables](https://www.jetbrains.com/help/writerside/variables.html)
