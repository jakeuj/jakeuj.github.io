# Ubuntu 的 NVIDIA 驅動、CUDA 工具與黑屏排查

<web-summary>依 GPU 型號與工作負載選 Ubuntu 驅動，區分主機驅動、容器內的 CUDA 執行環境及編譯器。</web-summary>

更新日期：2026-12-01

舊筆記記錄 Ubuntu 24.04 換顯卡後，登入時畫面變黑，只能從文字終端檢查。當時查到的 555、560 等版本是那次環境的資訊。重做前應先確定是桌面顯示、主機上編譯 CUDA，還是只需要執行 GPU 容器。

## 先查目前的狀態

```bash
lspci -nnk | grep -EA3 'VGA|3D|Display'
ubuntu-drivers list
nvidia-smi
```

前兩項用來核對 PCI 裝置及 Ubuntu 可提供的驅動。若 `nvidia-smi` 無法連到驅動，先檢查目前核心、驅動模組與 Secure Boot 的模組簽署狀態。若它能列出 GPU，但 `nvcc` 找不到，則另查是否有安裝編譯用的 Toolkit。[Ubuntu 安裝 NVIDIA 驅動](https://ubuntu.com/server/docs/how-to/graphics/install-nvidia-drivers/)

## CUDA 應該裝在哪裡

執行容器需要能用的主機驅動，並讓容器執行階段看得到 GPU。要在主機編譯才另外確認本機的 CUDA Toolkit。從 [NVIDIA 相容性文件](https://docs.nvidia.com/deploy/cuda-compatibility/) 看該應用程式所需的最低驅動與相容條件；`nvidia-smi` 顯示的 CUDA 版本不能單獨用來判斷裝了哪一版編譯器。

遇到黑屏時，可以在文字終端先保存上述輸出和目前驅動套件版本，再選擇 Ubuntu 提供的相容分支，保留回復所需的資訊。這次更新依文件核對，沒有重新換卡測試。使用 AMD 顯卡可參考 [Ubuntu 與 ROCm](Ubuntu-AMD-GPU.md)。
