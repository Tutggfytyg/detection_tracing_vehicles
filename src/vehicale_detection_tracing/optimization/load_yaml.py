import yaml
from pathlib import Path

class Load_Conf:

    def loading(self, conf_file_path: Path):
        with open(conf_file_path, "r", encoding="utf-8") as file:
            config = yaml.safe_load(file)
        return config
