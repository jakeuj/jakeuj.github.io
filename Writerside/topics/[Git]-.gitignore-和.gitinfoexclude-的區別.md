# Git 的 .gitignore 與 .git/info/exclude 怎麼選

<web-summary>用 .gitignore 共用規則、用 .git/info/exclude 保留本機規則，並以 git check-ignore 和 git ls-files 找出檔案仍被追蹤的原因。</web-summary>

> 首次發表：2023-12-25
>
> **更新日期：** 2026-11-26

團隊需要共用規則時，把它寫進 `.gitignore` 並提交。本機在這個 repo 才用到的規則可以放進 `.git/info/exclude`。兩者都處理未追蹤檔案。如果 `git status` 仍顯示檔案有修改，先用 `git ls-files -- 檔名` 看它是否已在索引裡。

## 按用途選規則的存放位置 {id="choose-ignore-file"}

| 範圍 | 規則位置 | 例子 |
| --- | --- | --- |
| 團隊共用 | `.gitignore`，隨提交一同分享 | 建置產物、團隊約定的本機設定檔名 |
| 這份本機 repo | `.git/info/exclude`，由 Git 放在 repo 的內部資料目錄 | 暫存的 `scratch.txt` |
| 個人跨 repo 通用 | Git 設定 `core.excludesFile` 指向的檔案 | 各專案都會產生的編輯器暫存檔 |

例如，在 repo 根目錄的 `.gitignore` 加上 `/build/`，可略過根目錄的 `build` 資料夾。在 `info/exclude` 加上 `/scratch.txt`，可略過這份 repo 的暫存檔。用這條命令查規則檔的實際位置，在 linked worktree 裡也適用。

```bash
git rev-parse --path-format=absolute --git-path info/exclude
```

同一份 repo 的 linked worktree 共用 `info/exclude`。要把個人規則限定在單獨一份本機 repo，可以使用獨立的 clone。

## 用 git check-ignore 查生效的是哪一條 {id="check-ignore"}

```bash
git check-ignore -v -- build/result.txt scratch.txt
git status --short --ignored
```

`git check-ignore -v` 會列出規則檔、行號、規則與被查詢的路徑。我在 macOS 用 Git 2.55.0 實測，上面兩個路徑分別命中 `.gitignore` 的 `/build/` 和 `.git/info/exclude` 的 `/scratch.txt`。

同一路徑同時有多個來源的規則時，`.gitignore` 的優先順序比 `info/exclude` 高，`info/exclude` 又比 `core.excludesFile` 高。在同個優先層級，最後一條符合的規則決定結果。子目錄的 `.gitignore` 可覆蓋父目錄的規則。

輸出中以 `!` 開頭的規則代表例外。實測在 `info/exclude` 加 `/keep.note`，再在根目錄 `.gitignore` 加 `!/keep.note`，`git check-ignore -v -- keep.note` 列出了例外規則，`git status --short` 仍把 `keep.note` 列為未追蹤。若上層目錄已被忽略，要先讓 Git 能走進該目錄，才能保留裡面的個別檔案。

## 檔案已被追蹤時先查索引 {id="tracked-files"}

```bash
git ls-files -- config.local.json
git check-ignore -v --no-index -- config.local.json
```

第一條若列出檔名，代表目前索引在追蹤它。第二條回答的是「假設先不看索引，這個路徑會符合哪條規則」。實測已追蹤的 `config.local.json` 命中 `/config.local.json`，修改仍會出現在 `git status`。

如果團隊決定停止追蹤，先把 `/config.local.json` 加入 `.gitignore`，再只從索引移除這個檔案。

```bash
git rm --cached -- config.local.json
git add -- .gitignore
git diff --cached --name-status
```

`git diff --cached` 會列出檔案刪除的暫存變更。`--cached` 保留執行當下的工作目錄檔案。其他人套用這筆提交時，Git 可能移除他們原先追蹤的副本。團隊可以先提供 `config.example.json`，並在提交前通知大家保留各自的設定。舊提交仍有歷史版本。

## skip-worktree 與 sparse-checkout 的用途 {id="skip-worktree-and-sparse"}

`skip-worktree` 是索引上的旗標，主要用於 sparse-checkout。`assume-unchanged` 則讓 Git 在某些檔案系統上少做變更檢查。兩種旗標都可能讓 `git status` 暫時省略檔案，切換分支或合併等操作仍可能需要處理它的內容。本機設定宜用「追蹤範本，忽略各自的實際設定」的做法。

如果曾對已追蹤的本機檔案設定旗標，可以先查再取消。`git ls-files -v` 的 `S` 表示 skip-worktree，小寫表示 assume-unchanged 也有設定。

```bash
git ls-files -v -- config.local.json
git update-index --no-skip-worktree -- config.local.json
git update-index --no-assume-unchanged -- config.local.json
git status --short -- config.local.json
```

如果目標是讓大型 repo 只把指定目錄取到工作目錄，直接用 `git sparse-checkout set --cone src` 管理目錄範圍。切換範圍時，Git 可能清掉被排除目錄內已忽略的檔案，先備份需要留存的本機檔。我在臨時 repo 確認，啟用後 `docs/guide.txt` 從工作目錄消失，`git ls-files -- docs/guide.txt` 仍查得到。執行 `git sparse-checkout disable` 後，檔案回到工作目錄。

## 參考資料 {id="references"}

- [Git 的忽略規則](https://git-scm.com/docs/gitignore)
- [git check-ignore](https://git-scm.com/docs/git-check-ignore)
- [git rm](https://git-scm.com/docs/git-rm)
- [git update-index](https://git-scm.com/docs/git-update-index)
- [git sparse-checkout](https://git-scm.com/docs/git-sparse-checkout)
- [舊版參考：Mengqi 的 Git 筆記](https://mengqi92.github.io/2020/07/17/hide-files-from-git/)
- [舊版參考：簡書的 gitignore 與 exclude 筆記](https://www.jianshu.com/p/f42254bc3ffb)
