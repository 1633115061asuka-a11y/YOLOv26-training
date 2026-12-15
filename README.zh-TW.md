# YOLOv26 鐵路軌道線檢測 — 訓練與 RK3588 匯出

一個針對地鐵銅線類別（`rail_line`）物件檢測的訓練／匯出流程。以 Ultralytics YOLO 與 YOLO26n 為主幹，並包含把訓練好的模型轉換成 RKNN 格式、部署到 Rockchip RK3588 的指令碼。

**作者：** Luna — 個人項目。

## 包含內容

- `train.py` — YOLO 訓練入口。
- `export.py` — 把訓練好的 `best.pt` 匯出為 RKNN（`rk3588`、opset 19）。
- `datasets.yaml` — 資料集設定（`rail_line` 類別與訓練／驗證清單）。
- `data/obj.names`、`data/obj.data`、`data/Train.txt`、`data/Validation.txt` — 類別與資料集清單設定。
- `MTR_train_env_requirements.txt` — 訓練時使用的 Python 環境。
- `导出rknn模型前的安装rknn-toolkit2步骤.txt` — 在 Windows／WSL 上安裝 `rknn-toolkit2` 的筆記（conda Python 3.10＋Ultralytics＋RKNN toolkit）。

## 工作流程

1. 收集並標註目標類別的圖片。
2. 把圖片與 YOLO 標籤放入 `data/obj_Train_data` 與 `data/obj_Validation_data`，並同步更新 `data/Train.txt` 與 `data/Validation.txt` 的路徑清單。
3. 按需要調整 `data/datasets.yaml`（如使用 YOLO 的 `data` 格式，亦要調整 `data/obj.data`）。
4. 訓練：
   ```bash
   cd bjmtr20260522_improved_improved_NG
   python train.py
   ```
   `train.py` 目前把 `epochs` 設為 2，作為快速驗證設定。正式訓練時請提高 epoch 數，並按需要調整 `imgsz`／batch size。
5. 匯出 RKNN（Linux／WSL、Python 3.10，並按隨附筆記安裝 `rknn-toolkit2`）：
   ```bash
   python export.py
   ```

## 工程亮點

- 完整物件檢測流程：資料集設定、YOLO 訓練、驗證與 RKNN 轉換。
- 為鐵路軌道線偵測建立單類別自訂資料集，並保留可重現的資料清單／設定結構。
- 匯出路徑針對嵌入式 RK3588 目標（`opset=19`）準備，並附上 `rknn-toolkit2`、PyTorch 與 Ultralytics 的環境筆記。
- 指令碼保持精簡、以依賴驅動；環境版本清單令訓練技術棧可以重現。

## 儲存庫內容說明

本儲存庫只包含原始碼與設定。已標註的圖片資料集（數千張圖片與標籤）、模型權重（`*.pt`、`*.onnx`、`*.rknn`）、`rknn-toolkit2` wheel、訓練輸出與樣本圖片均沒有提交。`data/Train.txt` 與 `data/Validation.txt` 內的路徑指向需要另行提供的檔案。

## 已知限制

- 目前提交的 `train.py` 是 `epochs=2` 的最小例子，不是最終基準。
- 沒有資料集或已訓練權重，模型無法開箱即用。
- RKNN 匯出需要 Linux／WSL 與相符版本的 `rknn-toolkit2`；不能在純 Windows Python 上執行。

## 作者

**Luna** — 個人項目。
