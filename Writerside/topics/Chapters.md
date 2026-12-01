# Chapters

以下用 Writerside 的章節和操作步驟示範折疊區塊的寫法。

## 縮合

可以設定 `collapsible="true"` 將章節設定為可展開 (預設：`false`)

![collapsible.png](collapsible.png){style="block"}

## procedure

```Markup
<procedure title="Add something" id="procedure-id">
   <p>Before adding something, create it.</p>
   <step>Do this.</step>
   <step>Do that.</step>
   <p>Congratulation! You've added something.</p>
</procedure>
```

## Output

{collapsible="true"}

<procedure title="Add something" id="procedure-id">
   <p>Before adding something, create it.</p>
   <step>Do this.</step>
   <step>Do that.</step>
   <p>Congratulation! You've added something.</p>
</procedure>

## Ref

[collapsible-chapter](https://www.jetbrains.com/help/writerside/structural-elements.html#collapsible-chapter)
