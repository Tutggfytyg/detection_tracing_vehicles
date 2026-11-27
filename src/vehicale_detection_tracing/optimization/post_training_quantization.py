from ultralytics import YOLO

class Post_Training_Quantization:

    def export_to_onnx_and_quantinize(self, model) -> None:
        model.export(
            format="onnx",
            quantize=8,
            data="configs/data.yaml",
            device=0,
            fraction=0.1,
        )


if __name__ == "__main__":
    ptq = Post_Training_Quantization()
    model = YOLO("runs/detect/runs/fine_tuning/ua_detrac_yolo26n_fine_tuning-8/weights/best.pt")
    ptq.export_to_onnx_and_quantinize(model)
