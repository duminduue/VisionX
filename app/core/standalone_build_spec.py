"""Standalone Windows build specification for VisionX."""

from __future__ import annotations


class StandaloneBuildSpec:
    REQUIRED_FIELDS = (
        "application_entry_point",
        "executable_name",
        "version",
        "target_platform",
        "one_file_bundle",
        "include_assets",
        "include_config_defaults",
        "exclude_secrets",
        "console_window",
    )

    DEFAULTS = {
        "application_entry_point": "main.py",
        "executable_name": "VisionX.exe",
        "version": "5.0.0",
        "target_platform": "windows-x64",
        "one_file_bundle": True,
        "include_assets": True,
        "include_config_defaults": True,
        "exclude_secrets": True,
        "console_window": False,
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
        for key in (
            "one_file_bundle",
            "include_assets",
            "include_config_defaults",
            "exclude_secrets",
            "console_window",
        ):
            if not isinstance(self.values.get(key), bool):
                errors.append(f"{key} must be a boolean")
        if self.values.get("target_platform") not in {"windows-x64", "windows-arm64"}:
            errors.append("target_platform is unsupported")
        if self.values.get("exclude_secrets") is not True:
            errors.append("secrets must be excluded from the build")
        return {"valid": not missing and not errors, "missing_fields": missing, "errors": errors}

    def as_dict(self):
        return dict(self.values)


def create_standalone_build_spec(overrides=None):
    return StandaloneBuildSpec(overrides)
