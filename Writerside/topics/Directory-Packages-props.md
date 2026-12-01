# Directory.Packages.props 實際管到哪些專案？

<web-summary>用 MSBuild 查出子專案採用的集中套件版本，並驗證巢狀設定檔如何改變套件來源。</web-summary>

更新日期：2026-12-01

同一套件出現在數個專案時，更新版本要先知道哪個檔案負責指定版本。NuGet 的 Central Package Management 適用於使用 `PackageReference` 的專案。以下在 macOS 與 .NET SDK 10.0.401 用兩層目錄驗證了設定導入行為。

## 版本與參考分開寫

在專案的上層建立 `Directory.Packages.props`。以下套件名稱與版本只用來檢查 MSBuild 評估結果。

```xml
<Project>
  <PropertyGroup>
    <ManagePackageVersionsCentrally>true</ManagePackageVersionsCentrally>
  </PropertyGroup>
  <ItemGroup>
    <PackageVersion Include="Demo.Library" Version="1.2.3" />
  </ItemGroup>
</Project>
```

需要該套件的子專案在自己的 `ItemGroup` 裡加入 `<PackageReference Include="Demo.Library" />`。只在上層列出版本，不會讓每個專案都參考該套件。

## 從子專案檢查

```shell
dotnet msbuild src/Example.csproj -getProperty:ManagePackageVersionsCentrally
dotnet msbuild src/Example.csproj -getItem:PackageVersion
```

第一次執行分別得到 `true` 和包含 `Demo.Library` 的項目。在 `src` 新增只有空 `Project` 元素的同名設定檔後，屬性變成空白，項目也消失。這個實驗只讀取專案評估結果，沒有安裝範例套件。

如果子目錄需要繼承上層清單，須在子設定檔明確匯入父檔。遇到某一組專案突然找不到版本時，從出錯的 `.csproj` 逐層向上找最近的同名檔，比從方案檔的位置推測更準確。[NuGet 集中套件管理文件](https://learn.microsoft.com/en-us/nuget/consume-packages/central-package-management)
