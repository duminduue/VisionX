"""Tests for the integrated eye tracking processing pipeline."""

from app.eye_tracking.eye_tracking_integration import EyeTrackingPipeline
from app.eye_tracking.gaze_cursor import GazeCursor
from app.eye_tracking.calibrated_mapper import CalibratedGazeMapper
from app.eye_tracking.calibration import CalibrationProfile
from app.eye_tracking.iris_detector import IrisPosition
from app.eye_tracking.eye_region_detector import EyeRegion


def build_pipeline():
    mapper = CalibratedGazeMapper(
        CalibrationProfile(0.1, 0.9, 0.1, 0.9), 1280, 720
    )
    return EyeTrackingPipeline(GazeCursor(mapper))


def sample():
    iris = IrisPosition(center_x=0.5, center_y=0.5, landmarks=())
    eye = EyeRegion(x_min=0.2, y_min=0.2, x_max=0.8, y_max=0.8, landmarks=())
    return iris, eye


def test_pipeline_does_not_process_before_activation():
    pipeline = build_pipeline()
    iris, eye = sample()
    assert pipeline.process(iris, eye) is None


def test_pipeline_processes_sample_when_active():
    pipeline = build_pipeline()
    pipeline.activate()
    iris, eye = sample()
    result = pipeline.process(iris, eye)
    assert result is not None
    assert 0 <= result.screen_x < 1280
    assert 0 <= result.screen_y < 720


def test_pipeline_pause_blocks_processing_and_resume_restores_it():
    pipeline = build_pipeline()
    pipeline.activate()
    iris, eye = sample()
    pipeline.pause()
    assert pipeline.paused
    assert pipeline.process(iris, eye) is None
    pipeline.resume()
    assert pipeline.process(iris, eye) is not None


def test_deactivation_blocks_processing_and_disables_cursor():
    pipeline = build_pipeline()
    pipeline.activate()
    pipeline.deactivate()
    iris, eye = sample()
    assert not pipeline.active
    assert pipeline.process(iris, eye) is None
