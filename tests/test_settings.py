from traycore import SettingsStore


def test_settings_store_uses_custom_directory(tmp_path):
    store = SettingsStore(
        "TestApp",
        directory=tmp_path,
    )

    assert store.directory == tmp_path
    assert store.path == tmp_path / "settings.json"


def test_settings_store_saves_and_loads_from_custom_directory(tmp_path):
    store = SettingsStore(
        "TestApp",
        defaults={
            "language": "en",
            "refresh_interval": 30,
        },
        directory=tmp_path,
    )

    assert store.save(
        {
            "language": "ru",
            "refresh_interval": 60,
        }
    )

    assert store.load() == {
        "language": "ru",
        "refresh_interval": 60,
    }


def test_settings_store_preserves_defaults(tmp_path):
    store = SettingsStore(
        "TestApp",
        defaults={
            "language": "en",
            "refresh_interval": 30,
        },
        directory=tmp_path,
    )

    assert store.load() == {
        "language": "en",
        "refresh_interval": 30,
    }


def test_settings_store_set_and_get(tmp_path):
    store = SettingsStore(
        "TestApp",
        directory=tmp_path,
    )

    assert store.set("language", "en")
    assert store.get("language") == "en"


def test_settings_store_reset(tmp_path):
    store = SettingsStore(
        "TestApp",
        defaults={
            "language": "en",
        },
        directory=tmp_path,
    )

    assert store.set("language", "ru")
    assert store.reset()

    assert store.load() == {
        "language": "en",
    }
