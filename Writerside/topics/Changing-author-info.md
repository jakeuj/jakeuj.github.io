# Git 提交作者寫錯了，先分清接下來要修哪一筆

開發者換電腦或在私人與工作專案間切換時，可以先查看目前儲存庫實際採用的作者設定。下面兩行會在自己的終端機顯示設定來源與值。

```bash
git config --show-origin --get user.name
git config --show-origin --get user.email
```

設定未來的作者與修正舊提交是兩件事。單一專案需要不同作者時，可以在該儲存庫的 local config 設定。若目的是統計報告把同一位作者的兩種寫法合併，可以用 `.mailmap`，再用 `git shortlog -sne` 核對顯示結果。

已共用的提交若改寫作者，該提交與後續提交的識別碼都會改變，其他人的分支也會受影響。本文的檢查只讀設定及歷史。 [Git 設定](https://git-scm.com/docs/git-config) · [Git mailmap](https://git-scm.com/docs/gitmailmap)
