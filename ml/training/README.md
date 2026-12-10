# ml/training — YOLO26 Baybayin glyph detector

Dataset: Roboflow `baybayin-3` v1 (CC BY 4.0), 59 classes. See `README.roboflow.txt`.

Run from the repo root:

```powershell
uv run ml/training/main.py      # evaluate best.pt on the test split (training block is commented out)
uv run ml/training/webcam.py    # live webcam detection, P = preprocessing mode, Q = quit
```

Trained weights: `runs/detect/runs/yolo26n_combined/weights/best.pt`

Not in git (too large): `train/`, `valid/`, `test/`, `runs/`, `*.pt`.
