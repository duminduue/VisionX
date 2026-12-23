"""Accuracy and stability checks for VisionX hand/face landmark trackers."""

import cv2
import numpy as np

from app.vision.hand_tracker import HandTracker
from app.vision.face_tracker import FaceTracker


def test_hand_tracker_handles_empty_frame():
    tracker = HandTracker()
    try:
        frame, results = tracker.process(None)
        assert frame is None
        assert results is None
    finally:
        tracker.close()


def test_face_tracker_handles_empty_frame():
    tracker = FaceTracker()
    try:
        frame, results = tracker.process(None)
        assert frame is None
        assert results is None
    finally:
        tracker.close()


def test_hand_tracker_returns_results_for_valid_frame():
    tracker = HandTracker()
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    try:
        processed, results = tracker.process(frame)
        assert processed is frame
        assert results is not None
        # A blank synthetic frame should not falsely report a hand.
        assert not results.multi_hand_landmarks
    finally:
        tracker.close()


def test_face_tracker_returns_results_for_valid_frame():
    tracker = FaceTracker()
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    try:
        processed, results = tracker.process(frame)
        assert processed is frame
        assert results is not None
        # A blank synthetic frame should not falsely report a face.
        assert not results.multi_face_landmarks
    finally:
        tracker.close()


def test_tracker_output_frame_dimensions_are_preserved():
    frame = np.zeros((360, 640, 3), dtype=np.uint8)
    hand_tracker = HandTracker()
    face_tracker = FaceTracker()
    try:
        frame, _ = hand_tracker.process(frame)
        frame, _ = face_tracker.process(frame)
        assert frame.shape == (360, 640, 3)
    finally:
        hand_tracker.close()
        face_tracker.close()
