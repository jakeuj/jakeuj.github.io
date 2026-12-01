# ABP.IO WEB應用程式框架 取得環境名稱

> 首次發表：2023-04-14

---

簡介下 Domain 取得環境名稱

## 結論

```
public class TestManager : DomainService
{
    private readonly IAbpHostEnvironment _abpHostEnvironment;

    public TestManager(IAbpHostEnvironment abpHostEnvironment)
    {
        _abpHostEnvironment = abpHostEnvironment;
    }

    public string GetEnv()
    {
        return _abpHostEnvironment.EnvironmentName;
    }
}
```

共用類別庫若只需要知道目前環境名稱，不必為了這個字串相依於 Web Host。舊筆記把 IAbpHostEnvironment 注入 DomainService，取 EnvironmentName 供診斷使用。測試時可注入可控制的環境資訊，避免結果依開發機上的設定改變。

環境名稱適合選擇診斷輸出或開發用行為。使用者是否能執行某操作仍應由授權規則決定，以免環境設定錯誤時意外放行。

[ABP 官方文件與歷史範例](https://github.com/abpframework/abp/blob/7.1.0/docs/en/Application-Startup.md)
