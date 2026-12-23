"""Performance smoke tests for VisionX computer-vision trackers."""

from time import perf_counter

import cv2
import numpy as np

from app.vision.hand_tracker import HandTracker
from app.vision.face_tracker import FaceTracker


def test_hand_tracker_processes_frames_within_reasonable_time():
    tracker = HandTracker()
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    try:
        # Warm up MediaPipe before timing to reduce one-time initialization impact.
        tracker.process(frame.copy())
        start = perf_counter()
        for _ in range(10):
            processed, results = tracker.process(frame.copy())
            assert processed is not None
            assert results is not None
        elapsed = perf_counter() - start
        average_ms = elapsed * 1000 / 10
        print(f"Hand tracker average processing time: {average_ms:.2f} ms/frame")
        # A generous smoke-test threshold catches hangs or major regressions,
        # not a promise of real-time FPS on every machine.
        assert average_ms < 2000
    finally:
        tracker.close()


def test_face_tracker_processes_frames_within_reasonable_time():
    tracker = FaceTracker()
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    try:
        tracker.process(frame.copy())
        start = perf_counter()
        for _ in range(10):
            processed, results = tracker.process(frame.copy())
            assert processed is not None
            assert results is not None
        elapsed = perf_counter() - start
        average_ms = elapsed * 1000 / 10
        print(f"Face tracker average processing time: {average_ms:.2f} ms/frame")
        assert average_ms < 2000
    finally:
        tracker.close()


def test_combined_tracker_processing_completes():
    hand_tracker = HandTracker()
    face_tracker = FaceTracker()
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    try:
        start = perf_counter()
        for _ in range(5):
            processed, hand_results = hand_tracker.process(frame.copy())
            processed, face_results = face_tracker.process(processed)
            assert processed.shape == frame.shape
            assert hand_results is not None
            assert face_results is not None
        elapsed = perf_counter() - start
        average_ms = elapsed * 1000 / 5
        print(f"Combined hand+face average processing time: {average_ms:.2f} ms/frame")
        assert average_ms < 4000
    finally:
        hand_tracker.close()
        face_tracker.close()
