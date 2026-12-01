# 啟動既有 Angular 專案：先找 Node.js 版本與鎖定檔

<web-summary>接手舊 Angular 專案時，從 package.json 確認 Angular 與啟動指令，依鎖定檔選用 Yarn 或 npm，再以專案內的 CLI 啟動開發伺服器。</web-summary>

> 首次發表：2018-12-26。2026-12-01 補上舊專案的版本判讀方式。

我當年的筆記是「切到 Angular 專案目錄，跑 `yarn install` 和 `yarn start`，然後開啟 4200 埠」。這條路徑適用於原本就用 Yarn、而且有定義 `start` 的專案。重新拿到一份舊程式碼時，可以先用下面三個線索還原它的環境。

1. 打開根目錄的 `package.json`，查 `@angular/core` 和 `@angular/cli` 的主版本。如果有 `.nvmrc` 或 `engines.node`，先對照它們和 Angular 的相容表，再選 Node.js 版本。新版 Node.js 可能不支援舊版 Angular 的建置工具。[Angular 版本相容表](https://angular.dev/reference/versions)
2. 看 `packageManager`、鎖定檔和 CI 安裝指令。有 `yarn.lock` 的專案沿用原本的 Yarn 版本；有 `package-lock.json` 的 npm 專案可用 `npm ci`。若兩個鎖定檔都在，先查 CI 用哪個，避免第一次安裝就改掉整棵相依關係。
3. 找 `scripts.start`。若內容是 `ng serve`，在含 `package.json` 的目錄執行下面對應的一組指令，便會使用專案安裝的 CLI。原稿先全域安裝 TypeScript 和 Angular CLI；既有專案已宣告本機相依套件時，可以省下這一步。

```bash
# Yarn 專案
yarn install
yarn start
```

```bash
# npm 專案，有已提交的 package-lock.json
npm ci
npm start
```

## 怎樣算啟動成功？

等終端機顯示編譯完成，再開啟它列出的本機網址，預設通常是 `http://localhost:4200`。改一行畫面文字並存檔，瀏覽器應會重新載入。若提示缺少 `start`，先看 `package.json` 列了哪些 scripts；若提示找不到 workspace，再確認自己是否位於含 `angular.json` 的 CLI 工作區。[Angular 開發伺服器](https://angular.dev/tools/cli/serve)
