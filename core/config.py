from pathlib import Path

import yaml

ROOT_DIR = Path(__file__).resolve().parents[1]

CONFIG_DIR = ROOT_DIR / "config"


def load_yaml(filename):
    config_path = CONFIG_DIR / filename

    if not config_path.exists():
        raise FileNotFoundError(f"Configuration not found: {config_path}")

    with open(config_path, "r", encoding="utf-8") as file:
        data = yaml.safe_load(file)

    return data or {}


VERSION = str(load_yaml("app_config.yaml")["version"])
ASSETS = ROOT_DIR / "assets"
DEMO_DIR = ASSETS / "demo"


def ensure_project_dir(config):
    project_dir = Path(config["default_project_dir"])

    if not project_dir.is_absolute():
        project_dir = ROOT_DIR / project_dir
    project_dir.mkdir(parents=True, exist_ok=True)

    return project_dir
