"""Windows installer specification and release validation for VisionX."""

from __future__ import annotations


class WindowsInstallerSpec:
    REQUIRED_FIELDS = (
        "product_name",
        "version",
        "publisher",
        "executable_name",
        "install_directory",
        "start_menu_shortcut",
        "desktop_shortcut",
        "uninstaller",
        "license_file",
    )

    DEFAULTS = {
        "product_name": "VisionX — AI-Controlled Computer",
        "version": "5.0.0",
        "publisher": "VisionX Project",
        "executable_name": "VisionX.exe",
        "install_directory": "{ProgramFiles}\\VisionX",
        "start_menu_shortcut": True,
        "desktop_shortcut": True,
        "uninstaller": True,
        "license_file": "LICENSE",
    }

    def __init__(self, overrides=None):
        self.values = dict(self.DEFAULTS)
        if overrides:
            self.values.update(overrides)

    def validate(self):
        missing = [
            key for key in self.REQUIRED_FIELDS
            if key not in self.values or self.values[key] in (None, "")
        ]
        errors = []
        for key in ("start_menu_shortcut", "desktop_shortcut", "uninstaller"):
            if not isinstance(self.values.get(key), bool):
                errors.append(f"{key} must be a boolean")
        return {
            "valid": not missing and not errors,
            "missing_fields": missing,
            "errors": errors,
        }

    def as_dict(self):
        return dict(self.values)


def create_windows_installer_spec(overrides=None):
    return WindowsInstallerSpec(overrides)
