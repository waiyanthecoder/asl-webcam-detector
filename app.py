from pathlib import Path

import cv2
from ultralytics import YOLO


def main():
    project_folder = Path(__file__).resolve().parent
    model_path = project_folder / "models/best.pt"
    if not model_path.is_file():
        raise SystemExit(f"Model file missing: {model_path}")

    model = YOLO(str(model_path))
    camera = cv2.VideoCapture(0)
    window_title = "ASL Webcam Detector"

    try:
        if not camera.isOpened():
            raise SystemExit("Could not open the webcam. Close other camera apps and try again.")

        while True:
            success, frame = camera.read()
            if not success:
                raise SystemExit("Could not read an image from the webcam.")

            result = model.predict(
                frame, imgsz=320, conf=0.5, device="cpu", verbose=False
            )[0]
            display = result.plot()

            status = "Press Q to quit"
            if len(result.boxes) == 0:
                status = "Show a sign clearly in frame | Press Q to quit"

            cv2.rectangle(display, (0, 0), (display.shape[1], 36), (25, 25, 25), -1)
            cv2.putText(
                display, status, (10, 24),
                cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1,
                cv2.LINE_AA,
            )
            cv2.imshow(window_title, display)

            if cv2.waitKey(1) & 0xFF in (ord("q"), ord("Q")):
                break
            if cv2.getWindowProperty(window_title, cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()