# VisionX V5.0 — User Manual

## About VisionX
VisionX is a Windows desktop application project intended to support computer interaction through gesture, eye/gaze, voice, and facial signals. Feature availability depends on the final integrated runtime and connected hardware.

## Getting started
1. Use a verified project build or follow the draft Windows installation guide for developer setup.
2. Launch VisionX using the confirmed application entry point or official packaged shortcut.
3. Review the dashboard and tracking status indicators.
4. Open Settings and select the webcam and microphone devices.
5. Keep tracking paused until you are ready to test a mode.

## Interaction modes
- **Gesture:** hand gestures and virtual-mouse interaction, subject to camera visibility and tracking readiness.
- **Eye tracking:** gaze-based pointer control and calibration, subject to camera and tracking support.
- **Voice assistant:** spoken command input, subject to microphone availability and the configured speech-recognition provider.
- **Unified interaction:** coordinates supported input adapters and mode priorities. Conflicts and confidence rules depend on the configured engine.

## Calibration and setup
- Position the webcam so your face and hands are visible as needed by the selected feature.
- Follow the on-screen eye calibration workflow before relying on gaze pointer precision.
- Adjust sensitivity settings gradually and verify cursor movement before enabling click or desktop actions.

## Controls and safety
- Use the application's Start, Stop, Pause, and Resume controls where available.
- Use the emergency stop feature if supported by the active build.
- Do not test desktop automation on unsaved work or sensitive applications.
- Review each command before allowing it to trigger file, window, or system actions.

## Voice and AI assistant
- Speak clearly and use the command format supported by the configured recognizer.
- Review recognized text and confidence indicators where available.
- External AI integrations are optional; configure provider credentials securely and never put API keys in source control.
- If an AI or speech provider is unavailable, disable that feature and use supported local controls.

## Troubleshooting
- **Camera unavailable:** check Windows camera permissions, device selection, and other apps using the camera.
- **Microphone unavailable:** check Windows microphone permissions and selected input device.
- **Tracking unstable:** improve lighting, adjust camera position, recalibrate, or lower sensitivity.
- **Cursor inaccurate:** recalibrate screen mapping and test with pointer movement only before enabling clicks.
- **Voice command not recognized:** check microphone level, language/provider settings, and command support.
- **Application error:** pause tracking, record the displayed error, and consult project technical documentation.

## Current release limitations
This manual is a draft based on the project's modular features and UI/test architecture. It does not claim that all camera, microphone, AI-provider, or Windows desktop automation paths have been validated in a real packaged release. Confirm the exact feature availability and controls in the final tested build before public release.
