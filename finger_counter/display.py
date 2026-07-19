"""On-screen text overlays: per-hand finger count, total, and FPS."""

import cv2

_FONT = cv2.FONT_HERSHEY_SIMPLEX


def draw_hand_count(frame, count, position):
    """Show one hand's finger count near the wrist (position=(x,y))."""
    cv2.putText(frame, str(count), position, _FONT, 1.2, (0, 255, 0), 2)


def draw_total(frame, total):
    """Show the total finger count (1-10) large in the top-left."""
    cv2.putText(frame, f"Total: {total}", (10, 50), _FONT, 1.5, (0, 0, 255), 3)


def draw_fps(frame, fps):
    """Show FPS in the top-right."""
    cv2.putText(frame, f"FPS: {fps:.0f}", (500, 30), _FONT, 0.7, (255, 255, 0), 2)
