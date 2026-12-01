# Git stash 與 Rider Shelf：怎麼保存未提交修改

<web-summary>實測 stash 的未追蹤檔、指定路徑與 apply，說明 Rider Shelf 的補丁適用場合。</web-summary>

> 首次發表：2023-12-25

要在 CLI 和 Rider 之間切換，我會用 Git stash：兩邊看到的是同一個儲存庫裡的 stash。若想從 IDE 選一組修改做成本機補丁，之後從 Shelf 選片段套回，Rider 的 Shelve 更直接。兩種暫存都應先確認保存範圍。

```bash
git stash push -u -m "selected" -- tracked notes
git stash show --include-untracked --name-only
git stash apply --index
git status --short
```

在隔離的本機 repo 實測，先修改已追蹤的 tracked 與 other，再新增未追蹤的 notes。上面的 push 暫存了 tracked 和 notes，other 留在工作樹。apply 後前兩個檔案回來，stash list 仍有該筆記錄。`--` 後面是 pathspec；`-u` 才把符合範圍的未追蹤檔一起收進去。

在 Rider 建立 Shelf 時先核對所選變更，還原時再看差異預覽。跨分支或工作樹已變動時可能需要解衝突；要交給其他人長期協作，應將確認過的內容提交到分支。這次實測涵蓋 Git CLI，Shelf 的操作依 JetBrains 文件。

[Git stash 手冊](https://git-scm.com/docs/git-stash) · [Rider 的 Shelve 與 Stash](https://www.jetbrains.com/help/rider/Shelving_and_Unshelving_Changes.html)
