# ABP 新手教學 No.10 範例程式

> 首次發表：2019-01-15

EventCloud 是 ASP.NET Boilerplate 的舊版多租戶活動範例。閱讀時可以從報名動作追程式：已登入使用者選擇活動、應用服務取得租戶與使用者身分、領域物件判斷能否加入，最後才寫入報名資料。如此能看出一條請求跨過哪些邊界。

適合檢查的案例有兩個。第一個是同一人重複報名，應驗證最後只有一筆有效資料。第二個是不同租戶各有同名活動，要用識別值與租戶範圍區分。這些是閱讀範例時可驗證的行為；完整的歷史程式、原圖與安裝流程見原作者文章。

[ASP.NET Boilerplate 的 EventCloud 原作者教學](https://aspnetboilerplate.com/Pages/Documents/Articles/Developing-MultiTenant-SaaS-ASP.NET-CORE-Angular/index.html)
