"""MediaPipe Hands wrapper: detect and draw the hand skeleton."""

import cv2
import mediapipe as mp


class HandDetector:
    """Detect up to 2 hands with the lightest model (model_complexity=0)."""

    def __init__(self):
        self._mp_hands = mp.solutions.hands
        self._mp_draw = mp.solutions.drawing_utils
        self._hands = self._mp_hands.Hands(
            static_image_mode=False,
            max_num_hands=2,
            model_complexity=0,  # 0 = lightest, good for integrated GPU
            min_detection_confidence=0.7,
            min_tracking_confidence=0.5,
        )

    def process(self, frame_bgr):
        """Process one BGR frame, return the MediaPipe result."""
        # MediaPipe needs RGB.
        rgb = cv2.cvtColor(frame_bgr, cv2.COLOR_BGR2RGB)
        # Mark non-writable for a small speedup (avoids a copy).
        rgb.flags.writeable = False
        results = self._hands.process(rgb)
        return results

    def draw_skeleton(self, frame_bgr, hand_landmarks):
        """Draw the points + connections (skeleton) of one hand onto the frame."""
        self._mp_draw.draw_landmarks(
            frame_bgr,
            hand_landmarks,
            self._mp_hands.HAND_CONNECTIONS,
        )

    def close(self):
        self._hands.close()
