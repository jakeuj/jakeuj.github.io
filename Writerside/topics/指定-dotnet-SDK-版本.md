# 指定 dotnet SDK 版本

<web-summary>在方案目錄執行 dotnet --version，然後用 dotnet --list-sdks 確認機器上有哪些版本。</web-summary>

更新日期：2026-12-01

## 確認 global.json 到底選到哪個 SDK

在方案目錄執行 dotnet --version，然後用 dotnet --list-sdks 確認機器上有哪些版本。命令列從目前工作目錄往父目錄尋找 global.json；從不同目錄啟動時，結果可能不同。

若希望專案維持指定主版本，請核對 rollForward 策略。原圖選的 latestMajor 允許使用較新的主版本；它不等於固定使用 .NET 8。選擇策略後應在方案目錄再次核對結果。 [官方參考：Microsoft 的 global.json 說明](https://learn.microsoft.com/en-us/dotnet/core/tools/global-json)

接續閱讀：[NuGet 集中套件管理](Directory-Packages-props.md)。


最近裝了 .NET 9.0，但專案是 .NET 8，所以想要指定 .NET SDK 版本

## global.json

Rider 設定方式

```mermaid
graph LR
A[Rider] -->B(Solution)
    B -->  |右鍵| C(管理 .NET SDK...)
    C -->  |.NET SDK| D(8.0)
    C -->  |前滾策略| E(latestMajor)
```

![sdk.png](sdk.png){style="block"}

![latest.png](latest.png){style="block"}

## REF

[使用 global.json 精準的選擇 .NET SDK 版本](https://blog.miniasp.com/post/2021/06/04/Choose-the-right-DotNet-SDK-version-using-global-json)
