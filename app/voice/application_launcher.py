"""Safely launch a small allowlist of Windows desktop applications by voice."""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from typing import Callable, Mapping


@dataclass(frozen=True)
class LaunchResult:
    success: bool
    application: str | None = None
    message: str = ""


class ApplicationLauncher:
    """Resolve friendly app names and launch without passing voice text to a shell."""

    DEFAULT_APPLICATIONS: Mapping[str, tuple[str, ...]] = {
        "notepad": ("notepad.exe",),
        "calculator": ("calc.exe",),
        "paint": ("mspaint.exe",),
        "file explorer": ("explorer.exe",),
        "explorer": ("explorer.exe",),
        "command prompt": ("cmd.exe",),
        "terminal": ("wt.exe",),
    }

    def __init__(
        self,
        applications: Mapping[str, tuple[str, ...]] | None = None,
        runner: Callable[..., object] | None = None,
        startfile: Callable[[str], object] | None = None,
    ) -> None:
        self._applications = {
            name.strip().lower(): tuple(command)
            for name, command in (applications or self.DEFAULT_APPLICATIONS).items()
        }
        self._runner = runner or subprocess.Popen
        self._startfile = startfile or getattr(os, "startfile", None)

    @property
    def available_applications(self) -> tuple[str, ...]:
        return tuple(sorted(self._applications))

    def launch(self, target: str | None) -> LaunchResult:
        if not target or not target.strip():
            return LaunchResult(False, message="Please specify an application to launch.")

        name = " ".join(target.strip().lower().split())
        command = self._applications.get(name)
        if command is None:
            return LaunchResult(
                False,
                message=f"Application '{target.strip()}' is not in the launch allowlist.",
            )

        try:
            if command == ("explorer.exe",) and self._startfile is not None:
                self._startfile(command[0])
            else:
                self._runner(list(command), shell=False)
        except (OSError, subprocess.SubprocessError) as exc:
            return LaunchResult(False, application=name, message=f"Could not launch {name}: {exc}")

        return LaunchResult(True, application=name, message=f"Launching {name}.")
