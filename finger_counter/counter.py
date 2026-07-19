"""Finger counting logic — pure, no cv2/mediapipe dependency.

This module only takes a list of landmarks (21 points per hand) and returns
the number of raised fingers. Being pure, it is easy to read and test without
a camera.
"""

# Landmark indices for the four fingers (index..pinky): tip vs PIP.
FINGER_TIPS = [8, 12, 16, 20]
FINGER_PIPS = [6, 10, 14, 18]

# Thumb & palm landmarks.
THUMB_TIP = 4
THUMB_MCP = 2
INDEX_MCP = 5   # base of index finger
PINKY_MCP = 17  # base of pinky finger


def count_fingers(landmarks):
    """Count the number of raised fingers on one hand (no handedness needed).

    Args:
        landmarks: list of 21 objects with .x and .y attributes (normalized
            0..1) from MediaPipe Hands.

    Returns:
        int number of raised fingers (0..5).
    """
    count = 0

    # --- Thumb: use hand geometry, not left/right label ---
    # The "outer" side of the thumb is derived from INDEX_MCP relative to
    # PINKY_MCP. The thumb is considered open when the tip is far enough to
    # the outer side of its MCP.
    index_mcp = landmarks[INDEX_MCP]
    pinky_mcp = landmarks[PINKY_MCP]
    thumb_tip = landmarks[THUMB_TIP]
    thumb_mcp = landmarks[THUMB_MCP]

    # Palm width as margin scale (robust to camera distance).
    hand_width = abs(index_mcp.x - pinky_mcp.x)
    # ponytail: margin 0.5x palm width; lower it if the thumb is hard to detect.
    margin = hand_width * 0.5

    if index_mcp.x < pinky_mcp.x:
        # Index on the left of screen -> thumb's outer side is left (x decreases).
        if thumb_tip.x < thumb_mcp.x - margin:
            count += 1
    else:
        # Index on the right of screen -> thumb's outer side is right (x increases).
        if thumb_tip.x > thumb_mcp.x + margin:
            count += 1

    # --- Other four fingers: tip above PIP (smaller y) = raised ---
    for tip_idx, pip_idx in zip(FINGER_TIPS, FINGER_PIPS):
        if landmarks[tip_idx].y < landmarks[pip_idx].y:
            count += 1

    return count


class _P:
    """Fake landmark for self-check purposes."""

    def __init__(self, x, y):
        self.x = x
        self.y = y


def demo():
    """Lightweight self-check: verify the finger-counting logic is correct."""

    def make_hand():
        # 21 default landmarks. Arrange palm: index on left, pinky on right.
        lm = [_P(0.5, 0.5) for _ in range(21)]
        lm[INDEX_MCP] = _P(0.4, 0.6)   # index-MCP on the left
        lm[PINKY_MCP] = _P(0.6, 0.6)   # pinky-MCP on the right
        lm[THUMB_MCP] = _P(0.42, 0.55)
        lm[THUMB_TIP] = _P(0.42, 0.55)  # thumb closed (above MCP)
        return lm

    # Full fist -> 0.
    fist = make_hand()
    assert count_fingers(fist) == 0, f"fist should be 0, got {count_fingers(fist)}"

    # Index finger only -> 1.
    idx = make_hand()
    idx[8] = _P(0.4, 0.1)   # index tip above
    idx[6] = _P(0.4, 0.4)   # index pip
    assert count_fingers(idx) == 1, f"index only should be 1, got {count_fingers(idx)}"

    # Thumb + index -> 2. Thumb opened to outer side (left, x decreases).
    both = idx[:]
    both[THUMB_TIP] = _P(0.1, 0.55)  # far left of MCP -> open
    assert count_fingers(both) == 2, f"thumb+index should be 2, got {count_fingers(both)}"

    print("counter.demo: OK")


if __name__ == "__main__":
    demo()
