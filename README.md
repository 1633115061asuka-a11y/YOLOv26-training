# YOLOv26 Rail-Line Detection — Training and RK3588 Export

A compact training/export pipeline for a custom single-class object detector (`rail_line`). It uses Ultralytics YOLO with a YOLO26n backbone and includes a script for converting the trained model to RKNN format for Rockchip RK3588 deployment.

**Author:** Luna — personal project.

## What is included

- `train.py` — YOLO training entry point.
- `export.py` — export a trained `best.pt` to RKNN (`rk3588`, opset 19).
- `datasets.yaml` — dataset configuration (`rail_line` class + train/validation lists).
- `data/obj.names`, `data/obj.data`, `data/Train.txt`, `data/Validation.txt` — class and dataset-list configuration.
- `MTR_train_env_requirements.txt` — the Python environment used for training.
- `导出rknn模型前的安装rknn-toolkit2步骤.txt` — notes for setting up `rknn-toolkit2` on Windows/WSL (conda Python 3.10 + Ultralytics + RKNN toolkit).

## Workflow

1. Collect and annotate images of the target class.
2. Place images and YOLO labels under `data/obj_Train_data` and `data/obj_Validation_data`, and keep the path lists in `data/Train.txt` and `data/Validation.txt` in sync.
3. Configure `data/datasets.yaml` (and `data/obj.data` if using the YOLO `data` format) as needed.
4. Train:
   ```bash
   cd bjmtr20260522_improved_improved_NG
   python train.py
   ```
   `train.py` currently sets `epochs=2` as a quick smoke-test configuration. Increase the epoch count and adjust `imgsz`/batch size for a real training run.
5. Export to RKNN (Linux/WSL, Python 3.10, `rknn-toolkit2` installed per the included notes):
   ```bash
   python export.py
   ```

## Engineering highlights

- End-to-end object-detection pipeline: dataset configuration, YOLO training, validation and RKNN conversion.
- Custom single-class dataset for rail-line detection, with a reproducible data-list/config structure.
- Export path specifically prepared for an embedded RK3588 target (`opset=19`), including the environment notes for `rknn-toolkit2`, PyTorch and Ultralytics.
- The scripts are intentionally small and dependency-driven; the environment pin list makes the training stack reproducible.

## Repository contents

This repository contains source and configuration only. The labelled image dataset (thousands of images and labels), model weights (`*.pt`, `*.onnx`, `*.rknn`), the `rknn-toolkit2` wheel, training runs and sample images are not committed. The lists in `data/Train.txt` and `data/Validation.txt` point to files that must be supplied separately.

## Known limitations

- The committed `train.py` is a minimal example with `epochs=2`; it is not a final benchmark.
- No dataset or trained weights are included, so the model cannot be run out of the box.
- RKNN export requires Linux/WSL and the matching `rknn-toolkit2` version; it does not run on plain Windows Python.

## Author

**Luna** — personal project.
