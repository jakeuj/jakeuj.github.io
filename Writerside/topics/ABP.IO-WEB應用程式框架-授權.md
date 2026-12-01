# ABP.IO WEB應用程式框架 授權

<web-summary>用書店的新增圖書功能連起 ABP 的權限定義、角色授權和應用服務檢查，再用兩種身分驗證 API。</web-summary>

> 首次發表：2021-07-26

這篇從 BookStore 的「新增圖書」功能看 ABP 如何授權。實作時有三個地方要對得起來：權限定義的名稱、角色拿到的授權，以及應用服務實際檢查的策略。只完成第一步，角色管理畫面可能已經看得到核取方塊，但 API 還不會因此拒絕未授權的呼叫。

## 從一個動作追到授權檢查 {id="book-add"}

在 Application.Contracts 的權限常數類別保留一個穩定名稱，例如 `BookStore.BookAdd`。讓模組的 `PermissionDefinitionProvider` 在既有群組下登錄它。接著在角色管理頁把這個權限授予能新增圖書的角色，並在提供新增操作的應用服務方法上使用同一個常數。

```csharp
[Authorize(BookStorePermissions.BookAdd)]
public async Task<BookDto> CreateAsync(CreateBookDto input)
{
    // BookAppService 先完成授權檢查，再進入既有的新增流程。
    return await CreateBookCoreAsync(input);
}
```

此片段中的 `CreateBookCoreAsync` 代表專案自己的新增方法。若沿用 `CrudAppService`，也可檢查服務為建立動作設定的 `CreatePolicyName`。權限字串要能在定義、服務和前端辨識為同一項。

## 從兩個帳號驗證 {id="check-users"}

以已登入但沒有該權限的帳號直接呼叫新增 API，預期拒絕且資料筆數不變；改用有權限的帳號才應建立新書。前端可依相同權限決定是否顯示按鈕。多租戶系統還要確認角色授權屬於實際登入的租戶。若變更後仍失敗，先核對登入身分與權限名稱，再看伺服器的授權記錄。

舊筆記使用 ABP 4.4 系列。維護 ABP 8 或 9 的專案，請以該版的授權文件及專案既有的權限管理模組為準。[ABP 9 授權文件](https://abp.io/docs/9.0/framework/fundamentals/authorization)

[書店的權限操作範例](ABP.IO-WEB應用程式框架-新手教學-No.06-開發教學-第-5-部分-授權.md)

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/zh-Hans/Authorization.md)
