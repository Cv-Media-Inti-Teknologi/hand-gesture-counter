"""Camera setup and frame reading."""

import cv2

FRAME_WIDTH = 640
FRAME_HEIGHT = 480


def open_camera(index=0):
    """Open the camera and cap resolution to 640x480 for light performance."""
    cap = cv2.VideoCapture(index)
    if not cap.isOpened():
        raise RuntimeError(f"Cannot open camera index {index}")
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
    return cap


def read_frame(cap):
    """Read one frame then mirror it so it feels like a mirror.

    Returns the frame (BGR) or None if the read fails.
    """
    ok, frame = cap.read()
    if not ok:
        return None
    # Horizontal mirror: the user's hand motion matches what's on screen.
    return cv2.flip(frame, 1)
