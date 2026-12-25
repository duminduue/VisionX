# VisionX V5.0 — Windows Installation Guide

## Status
This guide describes the planned Windows installation workflow. A packaged installer and signed release executable must be produced and validated before this guide can be treated as a verified end-user installation procedure.

## System requirements
- Windows 10 or Windows 11, 64-bit
- Webcam for camera-based gesture, eye, and facial tracking features
- Microphone for voice assistant features
- Working audio output for spoken assistant responses
- Internet connection only when downloading dependencies or using explicitly enabled external AI services

## Developer setup
1. Install Python 3.12 (64-bit).
2. Clone the repository:
   `git clone https://github.com/duminduue/VisionX.git`
3. Enter the project directory:
   `cd VisionX`
4. Create a virtual environment:
   `python -m venv .venv`
5. Activate it in PowerShell:
   `.venv\\Scripts\\Activate.ps1`
6. Install project dependencies using the repository's maintained dependency file. If a release requirements file is provided, use that file.
7. Run the existing automated tests:
   `python -m pytest -v`
8. Start the application using the repository's verified entry point. Confirm the entry point before issuing an end-user launch instruction.

## Planned installer workflow
1. Download the official VisionX V5.0 installer from the project's GitHub Releases page once a release package is published.
2. Verify the release checksum or signature if provided.
3. Run the installer and review the installation directory and shortcut options.
4. Complete installation.
5. Launch VisionX from the Start Menu shortcut.
6. Open settings and verify camera and microphone selection before enabling tracking.

## Safety and privacy
- Keep tracking disabled until the user explicitly starts it.
- Review permissions before enabling webcam, microphone, or desktop automation.
- Do not package API keys, tokens, private user profiles, or development secrets.
- Enable external AI services only after configuring credentials securely and reviewing provider privacy terms.

## Troubleshooting
- If the webcam or microphone is unavailable, check Windows device permissions and close applications that may be holding the device.
- If the app fails to start, capture the error message and consult the project's technical documentation.
- If Windows security warns about an unsigned build, do not bypass the warning unless the package has been independently verified as an official project release.

## Release validation notice
This document is a draft guide. Installer behavior, application entry point, dependency bundling, first-run device setup, upgrade/uninstall behavior, and the final release download must be validated against a real packaged build before publication.
