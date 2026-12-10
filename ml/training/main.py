from pathlib import Path

from ultralytics import YOLO

HERE = Path(__file__).resolve().parent          # ml/training — paths work from any folder
WEIGHTS = HERE / "runs/detect/runs/yolo26n_combined/weights"
DATA = str(HERE / "data.yaml")

if __name__ == "__main__":          # required on Windows when workers > 0
    # Fine-tuning? Use your old weights instead: YOLO(WEIGHTS / "best.pt")
    # model = YOLO(WEIGHTS / "best.pt")

    # model.train(
    #     data=DATA,
    #     epochs=300,
    #     patience=50,        # stop early if val mAP doesn't improve for 50 epochs
    #     imgsz=640,
    #     batch=-1,           # auto-fit batch size to your 6 GB GPU
    #     device=0,           # use the RTX 4050
    #     workers=4,          # set 0 if you get data-loading errors on Windows
    #     cache="ram",        # faster epochs; remove if the dataset is several GB
    #     amp=True,           # mixed precision: faster, less GPU memory
    #     cos_lr=True,        # smoother learning-rate decay
    #     close_mosaic=10,    # turn off mosaic augmentation for the last 10 epochs
    #     seed=0,             # repeatable runs
    #     project=str(HERE / "runs/detect/runs"),
    #     name="yolo26n_combined",
    #     plots=True,
    #     resume=True
    # )

    # Final, honest score on the untouched test set
    best = YOLO(WEIGHTS / "best.pt")
    best.val(data=DATA, split="test", project=str(HERE / "runs/detect"))
