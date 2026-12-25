"""End-to-end unit tests for multimodal event selection and dispatch."""

from app.core.unified_input import InputAction, InputSource, UnifiedInput
from app.core.input_priority import InputPriority
from app.core.input_conflict_resolver import InputConflictResolver
from app.core.confidence_controller import ConfidenceController
from app.core.global_interaction_control import GlobalInteractionControl
from app.core.unified_command_executor import UnifiedCommandExecutor


def event(source, action=InputAction.MOVE_CURSOR, confidence=0.95, payload=None):
    return UnifiedInput(source=source, action=action, confidence=confidence, payload=payload or {})


def test_voice_wins_competing_cursor_events():
    resolver = InputConflictResolver()
    gesture = event(InputSource.GESTURE)
    voice = event(InputSource.VOICE)
    result = resolver.resolve([gesture, voice])
    assert result == voice


def test_safety_stop_wins_over_cursor_move():
    resolver = InputConflictResolver()
    move = event(InputSource.GESTURE)
    stop = event(InputSource.VOICE, InputAction.STOP)
    assert resolver.resolve([move, stop]) == stop


def test_low_confidence_event_is_filtered_before_execution():
    controller = ConfidenceController()
    executor = UnifiedCommandExecutor()
    calls = []
    executor.register(InputAction.LEFT_CLICK, calls.append)
    low = event(InputSource.GESTURE, InputAction.LEFT_CLICK, confidence=0.2)
    approved = controller.filter(low)
    assert approved is None
    assert calls == []


def test_confident_event_dispatches_to_handler():
    controller = ConfidenceController()
    executor = UnifiedCommandExecutor()
    calls = []
    executor.register(InputAction.LEFT_CLICK, calls.append)
    high = event(InputSource.GESTURE, InputAction.LEFT_CLICK, confidence=0.95)
    approved = controller.filter(high)
    assert executor.execute(approved) is None
    assert calls == [high]


def test_paused_system_blocks_regular_command():
    control = GlobalInteractionControl()
    executor = UnifiedCommandExecutor()
    calls = []
    executor.register(InputAction.LEFT_CLICK, calls.append)
    click = event(InputSource.GESTURE, InputAction.LEFT_CLICK)
    assert control.pause()
    assert control.process(click) is None
    assert calls == []


def test_resume_allows_command_again():
    control = GlobalInteractionControl()
    executor = UnifiedCommandExecutor()
    calls = []
    executor.register(InputAction.LEFT_CLICK, calls.append)
    click = event(InputSource.GESTURE, InputAction.LEFT_CLICK)
    control.pause()
    assert control.resume()
    assert control.process(click) == click
    executor.execute(click)
    assert calls == [click]


def test_gesture_and_eye_tracking_events_keep_source_identity():
    gesture = event(InputSource.GESTURE, payload={"hand": "right"})
    gaze = event(InputSource.EYE_TRACKING, payload={"gaze": (100, 200)})
    assert gesture.source is InputSource.GESTURE
    assert gesture.payload["hand"] == "right"
    assert gaze.source is InputSource.EYE_TRACKING
    assert gaze.payload["gaze"] == (100, 200)


def test_voice_command_can_dispatch_mode_control():
    executor = UnifiedCommandExecutor()
    calls = []
    executor.register(InputAction.MODE_CONTROL, calls.append)
    command = event(InputSource.VOICE, InputAction.MODE_CONTROL, payload={"mode": "eye"})
    executor.execute(command)
    assert calls == [command]


def test_emergency_stop_blocks_following_regular_events():
    control = GlobalInteractionControl()
    move = event(InputSource.GESTURE)
    stop = event(InputSource.VOICE, InputAction.STOP)
    control.process(stop)
    assert control.process(move) is None


def test_no_candidate_event_is_not_executed():
    executor = UnifiedCommandExecutor()
    calls = []
    executor.register(InputAction.NONE, calls.append)
    none_event = event(InputSource.GESTURE, InputAction.NONE)
    assert executor.execute(none_event) is None
    assert calls == []
