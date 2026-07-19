"""Entry point: main real-time finger counter loop.

Run with:
    python -m finger_counter
Press 'q' to quit.
"""

import time

import cv2

from .camera import open_camera, read_frame, FRAME_WIDTH, FRAME_HEIGHT
from .counter import count_fingers
from .detector import HandDetector
from . import display


def main():
    cap = open_camera(0)
    detector = HandDetector()
    prev_time = time.time()

    # Window is resizable; the frame is scaled to follow its size.
    window_name = "Finger Counter (press 'q' to quit)"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    cv2.resizeWindow(window_name, FRAME_WIDTH, FRAME_HEIGHT)

    try:
        while True:
            frame = read_frame(cap)
            if frame is None:
                print("Failed to read camera frame, exiting.")
                break

            results = detector.process(frame)
            total = 0

            # results.multi_hand_landmarks holds the landmarks of each hand.
            if results.multi_hand_landmarks:
                for hand_landmarks in results.multi_hand_landmarks:
                    detector.draw_skeleton(frame, hand_landmarks)

                    count = count_fingers(hand_landmarks.landmark)
                    total += count

                    # Text position: near the wrist (landmark 0), to pixels.
                    wrist = hand_landmarks.landmark[0]
                    px = int(wrist.x * FRAME_WIDTH)
                    py = int(wrist.y * FRAME_HEIGHT)
                    display.draw_hand_count(frame, count, (px, py))

            # Total capped at 0..10 (max 2 hands x 5 fingers).
            display.draw_total(frame, total)

            # Compute FPS.
            now = time.time()
            fps = 1.0 / max(now - prev_time, 1e-6)
            prev_time = now
            display.draw_fps(frame, fps)

            # Scale the frame to the current window size for responsiveness.
            try:
                _, _, win_w, win_h = cv2.getWindowImageRect(window_name)
                if win_w > 0 and win_h > 0:
                    frame = cv2.resize(frame, (win_w, win_h))
            except cv2.error:
                pass  # window not ready yet; show original size

            cv2.imshow(window_name, frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        detector.close()
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
