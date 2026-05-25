import json
from pathlib import Path

class Config:
    def __init__(self, config_path: str = "config.json"):
        self.config_path = Path(config_path)
        self.workspace = self._load_workspace()

    def _load_workspace(self) -> Path:
        if not self.config_path.exists():
            raise FileNotFoundError("Файл config.json не найден.")

        with open(self.config_path, "r", encoding="utf-8") as file:
            data = json.load(file)

        if "workspace" not in data:
            raise KeyError("В config.json отсутствует параметр workspace.")

        workspace = Path(data["workspace"]).expanduser().resolve()
        workspace.mkdir(parents=True, exist_ok=True)

        return workspace