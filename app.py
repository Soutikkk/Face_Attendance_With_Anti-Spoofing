"""Webcam attendance demo with a movement-based liveness challenge."""

import argparse
from pathlib import Path

import cv2

from attendance import record_attendance
from liveness import MovementChallenge


def run(name: str, camera_index: int = 0, output: Path = Path("data/attendance.csv"), movement_threshold: float = 0.08) -> None:
    camera = cv2.VideoCapture(camera_index)
    if not camera.isOpened():
        raise RuntimeError(f"could not open camera {camera_index}")

    detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    challenge = MovementChallenge(threshold=movement_threshold)
    recorded = False
    try:
        while True:
            ok, frame = camera.read()
            if not ok:
                break
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(80, 80))
            for x, y, width, height in faces[:1]:
                cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 220, 0), 2)
                if not recorded and challenge.update(x + width / 2, frame.shape[1]):
                    record_attendance(name, output)
                    recorded = True
            message = "Liveness verified - attendance recorded" if recorded else "Move your face left or right"
            cv2.putText(frame, message, (20, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 220, 0), 2)
            cv2.imshow("Face Attendance", frame)
            if (cv2.waitKey(1) & 0xFF) == ord("q"):
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--name", required=True, help="name to record")
    parser.add_argument("--camera", type=int, default=0, help="camera device index")
    parser.add_argument("--output", type=Path, default=Path("data/attendance.csv"))
    parser.add_argument("--movement-threshold", type=float, default=0.08, help="normalized movement needed for liveness")
    args = parser.parse_args()
    run(args.name, args.camera, args.output, args.movement_threshold)


if __name__ == "__main__":
    main()
