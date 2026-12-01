# ABP.IO Override UI&#x3001;控制器&#x3001;服務&#x3001;DTO {id="ABP-IO-Override-UI-Controller-Service-DTO"}

> 首次發表：2021-07-27

---

找了老半天怎麼 override 模塊的控制器

這邊筆記一下網址順便先機翻一下

2021/8/23 補充

跟登入有關的程式碼如下

- [Volo.Abp.Account.Web.Areas.Account.Controllers.AccountController](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web/Areas/Account/Controllers/AccountController.cs#L51)
- [Volo.Abp.Account.Web.Pages.Account.LoginModel](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web/Pages/Account/Login.cshtml.cs#L85)
- [Volo.Abp.Account.Web.Pages.Account.IdentityServerSupportedLoginModel](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web.IdentityServer/Pages/Account/IdentityServerSupportedLoginModel.cs#L104)

其中的關係是

[AccountController](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web/Areas/Account/Controllers/AccountController.cs#L51) 提供 API 呼叫，但 Account 模塊不會呼叫這支 API，估計給你自己呼叫用的

[IdentityServerSupportedLoginModel](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web.IdentityServer/Pages/Account/IdentityServerSupportedLoginModel.cs#L104) 繼承 [LoginModel](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web/Pages/Account/Login.cshtml.cs#L85) 並替換，實際上專案跑的是以這段程式為主

而如果我們要修改原本專案的登入流程則是要

新增自訂 LoginModel 繼承自 [IdentityServerSupportedLoginModel](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web.IdentityServer/Pages/Account/IdentityServerSupportedLoginModel.cs#L104) 並替換掉 [LoginModel](https://github.com/abpframework/abp/blob/dev/modules/account/src/Volo.Abp.Account.Web/Pages/Account/Login.cshtml.cs#L85)

結論

```
namespace MyProjectName.Web.Pages.Account
{
    [Dependency(ReplaceServices = true)]
    [ExposeServices(typeof(LoginModel))]
    public class CustomLoginModel : IdentityServerSupportedLoginModel
    {
        private readonly ILogger<CustomLoginModel> _logger;

        public CustomLoginModel(
            IAuthenticationSchemeProvider schemeProvider,
            IOptions<AbpAccountOptions> accountOptions,
            IIdentityServerInteractionService interaction,
            IClientStore clientStore,
            IEventService identityServerEvents,
            IOptions<IdentityOptions> identityOptions,
            ILogger<CustomLoginModel> logger) : base(
            schemeProvider,
            accountOptions,
            interaction,
            clientStore,
            identityServerEvents,
            identityOptions)
        {
            _logger = logger;
        }

        public override async Task<IActionResult> OnGetAsync()
        {
            _logger.LogDebug("Test...........");

            return await base.OnGetAsync();
        }
    }
}
```

以自訂登入類別繼承自 `IdentityServerSupportedLoginModel` 並取代原本的 `LoginModel` 才是正確姿勢

參照 [UI/AspNetCore/Customization User Interface | Documentation Center | ABP.IO](https://docs.abp.io/en/abp/latest/UI/AspNetCore/Customization-User-Interface)

舊專案的登入頁使用 IdentityServer 專用的 PageModel。只替換一個同名類別，頁面仍可能解析到原服務。可以先從頁面實際要求的服務型別反查 DI 註冊，再在自訂模型的 OnGetAsync 放入不含個資的偵錯記錄，確認同一筆請求確實經過它。

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/4.4.0/docs/en/Customizing-Application-Modules-Overriding-Services.md)
