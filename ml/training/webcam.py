"""Live webcam detection with your trained Baybayin model.

Run:   uv run ml/training/webcam.py   (from the repo root)
Keys:  P = switch preprocessing mode (off -> enhance -> binary)
       Q or Esc = quit
"""

import time
from pathlib import Path

import cv2
from ultralytics import YOLO

MODEL_PATH = Path(__file__).resolve().parent / "runs/detect/runs/yolo26n_combined/weights/best.pt"
CAMERA_INDEX = 0   # 0 = built-in webcam; try 1 if you have an external camera
CONFIDENCE = 0.25  # lower = more detections (and more mistakes)

MODES = ["off", "enhance", "binary"]
CLAHE = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))


def preprocess(frame, mode):
    """Basic text preprocessing. Returns a 3-channel image the model can use."""
    if mode == "off":
        return frame

    # 1. Grayscale: text is about shape, not colour
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    # 2. Remove camera noise while keeping stroke edges sharp
    gray = cv2.bilateralFilter(gray, 7, 50, 50)
    # 3. Even out lighting / boost contrast locally (helps with shadows)
    gray = CLAHE.apply(gray)

    if mode == "binary":
        # 4. Adaptive threshold: black text on white, robust to uneven light
        gray = cv2.adaptiveThreshold(gray, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
                                     cv2.THRESH_BINARY, 31, 15)
        # 5. Close small gaps in strokes
        gray = cv2.morphologyEx(gray, cv2.MORPH_OPEN,
                                cv2.getStructuringElement(cv2.MORPH_RECT, (2, 2)))

    # The model expects 3 channels
    return cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)


def main():
    model = YOLO(MODEL_PATH)

    # CAP_DSHOW opens Windows webcams much faster than the default backend
    cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
    if not cap.isOpened():
        raise SystemExit(f"Could not open camera {CAMERA_INDEX}. Try CAMERA_INDEX = 1.")

    mode_i = 0
    prev = time.time()
    while True:
        ok, frame = cap.read()
        if not ok:
            print("Could not read a frame from the camera.")
            break

        mode = MODES[mode_i]
        processed = preprocess(frame, mode)

        results = model.predict(processed, conf=CONFIDENCE, device=0, verbose=False)
        annotated = results[0].plot()  # draws boxes + labels on the processed image

        now = time.time()
        fps = 1 / max(now - prev, 1e-6)
        prev = now
        cv2.putText(annotated, f"FPS: {fps:.0f}  Preprocess: {mode} (P)", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.imshow("Baybayin detection (Q to quit)", annotated)
        key = cv2.waitKey(1) & 0xFF
        if key in (ord("q"), 27):
            break
        if key == ord("p"):
            mode_i = (mode_i + 1) % len(MODES)

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
