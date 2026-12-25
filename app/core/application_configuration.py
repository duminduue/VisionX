"""Release configuration builder for VisionX desktop packaging."""

from __future__ import annotations


class ApplicationConfiguration:
    DEFAULTS = {
        "app_name": "VisionX",
        "version": "5.0.0",
        "window_title": "VisionX — AI-Controlled Computer",
        "startup_mode": "dashboard",
        "log_level": "INFO",
        "safe_mode": True,
        "auto_start_tracking": False,
        "allow_external_ai": False,
        "config_directory": "config",
        "data_directory": "data",
    }

    def __init__(self, overrides=None):
        self.values = dict(self.DEFAULTS)
        if overrides:
            self.values.update(overrides)

    def get(self, key, default=None):
        return self.values.get(key, default)

    def set(self, key, value):
        if not isinstance(key, str) or not key.strip():
            raise ValueError("configuration key must be a non-empty string")
        self.values[key] = value

    def validate(self):
        errors = []
        if not str(self.get("app_name", "")).strip():
            errors.append("app_name must not be empty")
        if not str(self.get("version", "")).strip():
            errors.append("version must not be empty")
        if self.get("startup_mode") not in {"dashboard", "gesture", "eye", "voice"}:
            errors.append("startup_mode is unsupported")
        if self.get("log_level") not in {"DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"}:
            errors.append("log_level is unsupported")
        if not isinstance(self.get("safe_mode"), bool):
            errors.append("safe_mode must be a boolean")
        if not isinstance(self.get("auto_start_tracking"), bool):
            errors.append("auto_start_tracking must be a boolean")
        if not isinstance(self.get("allow_external_ai"), bool):
            errors.append("allow_external_ai must be a boolean")
        return {"valid": not errors, "errors": errors}

    def as_dict(self):
        return dict(self.values)


def create_application_configuration(overrides=None):
    return ApplicationConfiguration(overrides)
