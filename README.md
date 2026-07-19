# Finger Counter (CLI, Real-time)

Detect & count raised fingers (1–10) in real time from a laptop camera using
`opencv-python` + `mediapipe`. Optimized for mid-range laptops: 640×480 frames
and the lightest MediaPipe model (`model_complexity=0`).

## Structure

```
finger_counter/
├── camera.py     # open camera 640x480 + read/mirror frame
├── counter.py    # finger-counting logic (pure, no cv2/mediapipe)
├── detector.py   # MediaPipe Hands wrapper (detection + skeleton)
├── display.py    # text overlays (per-hand, total, FPS)
└── __main__.py   # main loop
run.py            # alternative launcher
```

## Installation

> Important: use **Python 3.12** and **mediapipe 0.10.21**.
> The latest mediapipe (0.10.35) removed `mp.solutions.hands` used by this
> program, and Python 3.13/3.14 are not supported yet.

```powershell
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Running

```powershell
python -m finger_counter
```

or:

```powershell
python run.py
```

Press **`q`** to quit.

## Test the logic (no camera)

```powershell
python -m finger_counter.counter
```
