# GCP Task 2. Download the challenge notebook

> 首次發表：2023-09-05

在 Workbench 開好的 JupyterLab 裡，這一步要找的是練習檔 `vertex-challenge-lab.ipynb`。舊筆記裡的目錄是 `quests/vertex-ai/vertex-challenge-lab`，位於 Google 的 training-data-analyst 儲存庫。先確認工作目錄和檔名，再處理相依套件，可避免把套件裝到別的練習環境。

開啟檔案後，我在 Setup 儲存格填入這次實驗的專案與儲存空間名稱。若匯入套件失敗，先在筆記本執行 `import sys; print(sys.executable)` 確認核心使用的直譯器，再對照安裝套件時的環境。環境和資料位置都正確，才繼續訓練。

![Open the notebook file vertex-challenge-lab.ipynb.](dotblogs-249e9ecd-1693900854.jpg)

![將專案Id與Storage名稱填進去Setup區段](dotblogs-249e9ecd-1693901278.jpg)![將專案Id與Storage名稱填進去Setup區段 2](dotblogs-249e9ecd-1693903357.jpg)

[Google 課程原始碼](https://github.com/GoogleCloudPlatform/training-data-analyst) · [原實驗](https://www.cloudskillsboost.google/focuses/22019?parent=catalog) · [下一步：在筆記本訓練模型](GCP-Task-3.-Build-and-train-your-model-locally-in-a-Vertex-notebook.md)
