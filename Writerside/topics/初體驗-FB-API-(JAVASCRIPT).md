# Facebook JavaScript SDK 初體驗：腳本載入後，何時可以呼叫 FB？

<web-summary>從 2011 年的動態載入範例理解 fbAsyncInit 與 FB.init 的先後順序，並區分 SDK 就緒、使用者登入與取得資料授權。</web-summary>

> 首次發表：2011-07-19。舊版 all.js 的路徑僅供歷史參考。

我第一次接 Facebook API，只做了一件事：等 SDK 初始化完成後跳出一個 `alert`。這個小例子很適合回答一個常見問題：網頁自己的 JavaScript 已經開始跑，此時 `FB` 可能還沒出現，應該在哪裡放第一個依賴 SDK 的動作？

## 把就緒訊息放在哪裡

原稿先設定 `window.fbAsyncInit`，再建立非同步的 `script` 元素，載入當時的 `zh_TW/all.js`，並把元素放到 `fb-root`。SDK 載入後才會呼叫這個回呼。保留下來值得參考的是這個順序；今天接手網站時，請從 Meta 的 Quickstart 取得目前的 `sdk.js` 載入片段與支援的版本。

下面是回呼內的寫法示意。先以應用程式自己的公開 App ID 和支援的版本替換兩個佔位字串，將此段放在官方載入片段之前；若已經貼了整份官方範例，直接在它既有的回呼裡加上訊息即可。[Meta 的 JavaScript SDK Quickstart](https://developers.facebook.com/docs/javascript/quickstart/)

```javascript
window.fbAsyncInit = function () {
  FB.init({
    appId: "YOUR_PUBLIC_APP_ID",
    version: "YOUR_SUPPORTED_GRAPH_API_VERSION"
  });
  console.log("Facebook SDK 已初始化");
};
```

## 看到訊息，能證明什麼？

看到上面的訊息，表示回呼已執行，程式也跑過 `FB.init`。它不會替使用者完成登入或同意權限。原稿的 `alert` 同樣只測到初始化這一步；如果要顯示使用者資料，應另外處理登入、同意與拒絕授權的結果。

若一直看不到訊息，先在瀏覽器 Network 確認 SDK 腳本是否成功載入，再到 Console 找載入失敗或初始化參數錯誤。若訊息出現兩次，檢查頁面是否重複載入 SDK 或註冊了兩份初始化邏輯。
