# VisionX Phase 09 — Real-System Validation Checklist

Use this checklist on the target Windows computer before claiming live end-to-end validation.

- [ ] Run the complete pytest suite and save its output.
- [ ] Start the app and verify webcam preview with the actual camera.
- [ ] Verify hand landmarks and gesture recognition against representative live samples.
- [ ] Check virtual mouse mapping, click, drag, scroll, and pause behavior.
- [ ] Complete eye/gaze calibration and evaluate cursor error over multiple targets.
- [ ] Test voice recognition using the configured microphone and supported commands.
- [ ] Verify facial movement signals from live camera input.
- [ ] Exercise unified modality selection, conflict handling, priority, and global emergency stop.
- [ ] Verify Windows automation only with safe, controlled test actions.
- [ ] Measure end-to-end interaction latency and FPS while the app is running.
- [ ] Record CPU and RAM use during idle and active tracking.
- [ ] Run a sustained session; record duration, interruptions, errors, and recovery.
- [ ] Review diagnostic summaries and attach logs/screenshots to the validation record.

## Reporting
Clearly distinguish automated unit-test results, simulated diagnostic results, and live hardware/end-to-end results. Do not treat one as evidence for the others.
