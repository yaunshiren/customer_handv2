from pathlib import Path

from app.config import Settings


def test_app_env_defaults_to_development(monkeypatch) -> None:
    monkeypatch.delenv("APP_ENV", raising=False)

    settings = Settings(_env_file=None)

    assert settings.app_env == "development"


def test_app_env_can_be_overridden_by_environment(monkeypatch) -> None:
    monkeypatch.setenv("APP_ENV", "test")

    settings = Settings(_env_file=None)

    assert settings.app_env == "test"


def test_app_env_can_be_loaded_from_dotenv(monkeypatch, tmp_path: Path) -> None:
    monkeypatch.delenv("APP_ENV", raising=False)
    env_file = tmp_path / ".env"
    env_file.write_text("APP_ENV=staging\n", encoding="utf-8")

    settings = Settings(_env_file=env_file)

    assert settings.app_env == "staging"
