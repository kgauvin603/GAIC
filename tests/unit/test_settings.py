from app.core.settings import Settings


def test_settings_defaults_load():
    settings = Settings()
    assert settings.app_name == "end-state-architecture"
    assert settings.app_home == "/mnt/apps/end-state-architecture"
