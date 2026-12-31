# Face Attendance With Anti-Spoofing

A small, privacy-conscious starter for webcam attendance. The app detects faces with OpenCV, asks the person to move their face to prove liveness, and records a timestamped attendance event in a local CSV file.

## Requirements

- Python 3.10+
- A webcam

Install dependencies:

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

## Run

```bash
python app.py --name "Your Name"
```

Press `q` to quit. Attendance is written to `data/attendance.csv`; no camera frames are saved. Each successful liveness challenge records one event for the current run.

## Important limitation

If the camera does not open, try another device with `--camera 1`. On Linux, check that the current user has permission to access the webcam.

This is an educational baseline, not a security-grade biometric system. The liveness check is a movement challenge and can be bypassed by a sophisticated replay or 3-D attack. Production deployments should add consent, retention controls, access controls, and a tested presentation-attack-detection model.

## Privacy notes

- Camera frames are processed in memory and are not written to disk by this app.
- Attendance records contain only the supplied name and a UTC timestamp.
- Treat `data/attendance.csv` as sensitive and protect or delete it according to your local policy.

## Project layout

- `app.py` — webcam application and CLI
- `attendance.py` — CSV persistence
- `liveness.py` — movement-based liveness challenge
- `requirements.txt` — runtime dependencies
- `tests/` — deterministic unit tests
