# VisionX — AI-Controlled Computer

VisionX is a Python-based desktop application that explores touchless computer interaction through computer vision and AI.

The long-term vision combines hand gesture recognition, eye tracking, head/facial movement, and voice commands in one modular Windows desktop experience.

## Product Roadmap

| Release | Focus |
|---|---|
| V1.0 | Gesture-Controlled Virtual Mouse |
| V2.0 | Eye Tracking |
| V3.0 | Voice AI Assistant |
| V4.0 | Facial interaction and advanced AI |
| V5.0 | Fully integrated multimodal control |

## Development Phases

1. Project Planning & Environment Setup
2. Computer Vision Foundation
3. Gesture-Controlled Virtual Mouse
4. Eye Tracking
5. Voice AI Assistant
6. Unified Multimodal Interaction Engine
7. Desktop Application UI
8. Advanced AI Intelligence
9. Testing & Performance Optimization
10. Final Product Integration & Release

## Planned Technology Stack

- Python 3.12
- OpenCV and MediaPipe
- PyTorch and scikit-learn
- PySide6
- Speech recognition / Whisper
- PyAutoGUI and Windows APIs
- pytest and logging

> The stack and roadmap describe the planned direction. Features will be implemented and documented phase by phase.

## Development Setup

Use Python 3.12 to create a virtual environment:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies when the relevant development phase defines them:

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Project Structure

```text
VisionX/
├── app/
│   ├── core/
│   ├── vision/
│   ├── gestures/
│   ├── eye_tracking/
│   ├── face_tracking/
│   ├── voice/
│   ├── ai/
│   ├── control/
│   ├── desktop/
│   ├── ui/
│   ├── settings/
│   └── monitoring/
├── assets/
├── config/
├── docs/
├── tests/
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
└── main.py
```

## Project Status

**Current stage:** Phase 01 — Project Planning & Environment Setup.

This is an active development project. Implementation status will be updated as each phase is completed.

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
