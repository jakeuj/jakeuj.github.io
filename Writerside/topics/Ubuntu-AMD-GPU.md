# Ubuntu 安裝 AMD GPU 驅動前，先核對顯示卡與 ROCm

<web-summary>區分桌面顯示和 GPU 運算需求，用型號、Ubuntu 版本與核心對照 ROCm 相容矩陣。</web-summary>

更新日期：2026-12-01

舊環境使用 Ubuntu 22.04 系列，留下的是 Jammy 與 ROCm 6.0 的安裝紀錄。若現在要重建環境，先把機器的發行版、核心及 PCI 裝置資料記下來。

```bash
cat /etc/os-release
uname -r
lspci -nnk | grep -EA3 'VGA|3D|Display'
```

## 顯示輸出與運算工作

確認桌面顯示時，先看 PCI 裝置下方的核心驅動。要執行 ROCm 工作負載，還要用完整 GPU 型號核對 ROCm 版本、作業系統及核心。名稱相似的 Radeon 消費卡和 Radeon Pro 可能落在不同產品表。[AMD 相容矩陣](https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html)

![7900XT.png](7900XT.png){style="block"}

安裝步驟請從矩陣支援的版本進入對應發行版文件，再檢查裝置權限與框架能否列出 GPU。桌面已經能顯示，只能驗證顯示這一層。舊版安裝器的套件路徑含有 `jammy` 和版本號，換 Ubuntu 版本時需重新選擇。

![7900Driver.png](7900Driver.png){style="block"}

本次沒有重裝 AMD GPU。另一台使用 NVIDIA 顯卡的機器可看 [Ubuntu NVIDIA 驅動與 CUDA](Nvidia-Driver.md)。
