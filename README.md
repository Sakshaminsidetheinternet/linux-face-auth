# Linux Face Auth — Enrolment and Training Scripts

A small companion repository containing early scripts for capturing face samples and preparing a face-recognition model for a Linux authentication experiment.

## What is included

- `scripts/capture_name.py` — captures face data associated with a name.
- `scripts/train_model.py` — training/model-preparation script.
- `scripts/haarcascade_frontalface_default.xml` — Haar cascade face-detection model asset.

This repository is a small prototype/scaffold. It is separate from the more feature-rich `linux_face_auth` repository, which contains the camera UI, liveness logic and PAM helper.

## Technology

- Python
- OpenCV
- Haar cascade face detection
- Face-data capture and model preparation

## Setup

Create a Python virtual environment and install OpenCV:

```bash
git clone https://github.com/Sakshaminsidetheinternet/linux-face-auth.git
cd linux-face-auth
python -m venv .venv
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
# .venv\Scripts\Activate.ps1
pip install opencv-python
```

Review the scripts for any additional dependencies and local paths before running them.

## Run

```bash
python scripts/capture_name.py
python scripts/train_model.py
```

Check each script's prompts and expected data directory before use. Do not assume the scripts alone provide a complete Linux login integration.

## Demo and screenshots

No verified public demo or screenshots are currently included. A terminal/camera screenshot from a controlled test setup would be a useful addition.

## Safety and privacy

Face images and derived biometric data are sensitive. Use only your own data or data collected with informed consent. Keep local datasets out of version control, restrict filesystem permissions and provide a way to delete stored samples. This prototype must not be used as the sole authentication factor for a real system.

## Author

**Saksham Gupta** — [GitHub](https://github.com/Sakshaminsidetheinternet)
