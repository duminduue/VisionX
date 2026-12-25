"""Tests for VisionX tracking status indicators."""

import pytest

pytest.importorskip("PySide6")
from PySide6.QtWidgets import QApplication, QWidget, QLabel

from app.ui.tracking_status import create_tracking_status_panel


@pytest.fixture(scope="module")
def app():
    instance = QApplication.instance() or QApplication([])
    yield instance


def test_returns_widget(app):
    assert isinstance(create_tracking_status_panel(), QWidget)


def test_has_object_name(app):
    assert create_tracking_status_panel().objectName() == "trackingStatusPanel"


@pytest.mark.parametrize("track", ["camera", "hand", "eye", "face", "voice"])
def test_initial_status_inactive(app, track):
    panel = create_tracking_status_panel()
    assert panel.get_status(track) is False
    assert panel.indicators[track].text() == f"{track.title()} tracking: inactive"


@pytest.mark.parametrize("track", ["camera", "hand", "eye", "face", "voice"])
def test_updates_active_status(app, track):
    panel = create_tracking_status_panel()
    panel.set_status(track, True, "connected")
    assert panel.get_status(track) is True
    assert panel.indicators[track].text() == f"{track.title()} tracking: active — connected"


def test_updates_status_inactive(app):
    panel = create_tracking_status_panel()
    panel.set_status("hand", True)
    panel.set_status("hand", False)
    assert panel.get_status("hand") is False


def test_unknown_track_raises_on_set(app):
    with pytest.raises(ValueError):
        create_tracking_status_panel().set_status("body", True)


def test_unknown_track_raises_on_get(app):
    with pytest.raises(ValueError):
        create_tracking_status_panel().get_status("body")


def test_all_five_indicators_created(app):
    assert len(create_tracking_status_panel().indicators) == 5
