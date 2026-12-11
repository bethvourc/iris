from __future__ import annotations

from pathlib import Path

from iris.config import _bool_env, default_project_root


def test_default_project_root_uses_iris_project_root_env(
    monkeypatch,
    tmp_path: Path,
) -> None:
    monkeypatch.setenv("IRIS_PROJECT_ROOT", str(tmp_path))

    assert default_project_root() == tmp_path.resolve()


def test_default_project_root_falls_back_to_cwd(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.delenv("IRIS_PROJECT_ROOT", raising=False)
    monkeypatch.chdir(tmp_path)

    assert default_project_root() == tmp_path.resolve()


def test_blank_bool_env_uses_default(monkeypatch) -> None:
    for blank in ("", "  "):
        monkeypatch.setenv("IRIS_MEETING_CONSENT_REQUIRED", blank)
        assert _bool_env("IRIS_MEETING_CONSENT_REQUIRED", True) is True
        assert _bool_env("IRIS_MEETING_CONSENT_REQUIRED", False) is False


def test_explicit_false_bool_env_overrides_default(monkeypatch) -> None:
    monkeypatch.setenv("IRIS_MEETING_CONSENT_REQUIRED", "false")
    assert _bool_env("IRIS_MEETING_CONSENT_REQUIRED", True) is False
