from ultralytics import YOLO
from pathlib import Path
from src.vehicale_detection_tracing.optimization.load_yaml import Load_Conf

class Post_Training_Quantization(Load_Conf):
    def __init__(self, conf_path: Path) -> None:
        self.conf_path = conf_path
        self.model_conf = self.loading(conf_path)
        self.model = YOLO(self.model_conf["model"]["path"])

    def export_to_onnx_and_quantinize(self, conf_path: Path, data_path: Path) -> None:

        conf = self.loading(conf_path)
        self.model.export(
            data=data_path,
            **conf
        )


if __name__ == "__main__":
    model_conf_path = Path("configs/ft_ua_detrac_yolo26n_model.yaml")
    ptq = Post_Training_Quantization(model_conf_path)
    conf_path = Path("configs/quantization_and_export.yaml")
    data_path = Path("configs/data.yaml")
    ptq.export_to_onnx_and_quantinize(conf_path, data_path)
