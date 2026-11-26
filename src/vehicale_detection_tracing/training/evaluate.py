from ultralytics import YOLO
import yaml
from pathlib import Path

def load_config(conf_path: Path) -> dict:
    with conf_path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)

conf = load_config(Path("configs/evaluate.yaml"))

model = YOLO(conf["model"])

def main():
    # Validate on dataset split
    metrics = model.val(
    data='configs/data.yaml',
    cfg="configs/evaluate.yaml"
    )

    # Print key summary metrics
    print(f"mAP50-95: {metrics.box.map}")
    print(f"mAP50:    {metrics.box.map50}")
    print(f"Precision: {metrics.box.mp}")
    print(f"Recall:    {metrics.box.mr}")

if __name__ == "__main__":
    main()
