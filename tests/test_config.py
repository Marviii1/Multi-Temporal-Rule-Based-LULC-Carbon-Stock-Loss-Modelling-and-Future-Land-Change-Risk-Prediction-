from pathlib import Path

from src.config import load_project_config


def test_config_loading():
    config = load_project_config("config/project_config.yml")
    assert config["project"]["name"] == "LandChange Carbon Intelligence"
    assert Path(config["_project_root"]).exists()
