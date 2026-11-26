from ultralytics import YOLO
from src.logger import logger
from src.vehicale_detection_tracing.training.time_tracker import TrainingTimeTracker
from pathlib import Path
import yaml


class Fine_tuning(TrainingTimeTracker):

    def cuclculate_time(self, model) -> None:

        model.add_callback("on_train_start", self.on_train_start)
        model.add_callback("on_train_epoch_start", self.on_train_epoch_start)
        model.add_callback("on_train_epoch_end", self.on_train_epoch_end)
        model.add_callback("on_train_end", self.on_train_end)

    def run(self, model) -> None:

        self.cuclculate_time(model)

        results = model.train(
            data="configs/data.yaml",
            cfg="configs/fine_tuning.yaml",
        )
        logger.info("fine-tuning completed")
        logger.info("Results: %s", results)


def load_training_config(conf_path: Path) -> dict:
    with conf_path.open("r", encoding="utf-8") as file:
        return yaml.safe_load(file)

if __name__ == "__main__":
    config_path = Path("configs/fine_tuning.yaml")
    config = load_training_config(config_path)
    total_epochs: int = config["epochs"]
    fine_tune = Fine_tuning(total_epochs)
    fine_tune.run(config["model"])
