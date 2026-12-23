from pathlib import Path
from src.vehicale_detection_tracing.data.data_paths import train_set_path, test_set_path
from src.vehicale_detection_tracing.data.validation.images import Image_Validation
from src.vehicale_detection_tracing.data.execute_validation.pattern import (
    Validation_Template,
)
import numpy as np


class Execute_Images_Validation(Image_Validation, Validation_Template):
    def __init__(self, splits, supported_extetions: list[str]) -> None:
        super().__init__()
        for split_name, split_dir in splits.items():
            self.total_in_splits[split_name] = self.num_of_total_images(
                split_dir, supported_extetions
            )

    def execute_readableness_image_validation(self, splits, supported_ext: list[str]):
        splits_res = self.executig_template(
            splits,
            self.readableness_image_validation,
            supported_images_extention=supported_ext,
        )
        error_msg = "unreadable images"
        return self.checking_validationing(splits_res, error_msg)

    def logging_readableness_image_validation_res(
        self, splits_res, supported_ext: list[str]
    ) -> None:
        val_result = self.execute_readableness_image_validation(
            splits_res, supported_ext
        )
        val_type = "image readablness"
        self.logging_blank(val_result, val_type)

    def execute_dimensions_validation(
        self,
        splits,
        supported_ext: list[str],
        expected_ratio: float,
    ):

        splits_res = self.executig_template(
            splits,
            self.dimensions_validation,
            supported_images_extention=supported_ext,
            expected_ratio=expected_ratio,
        )

        error_msg = "invalid dimentions"
        return self.checking_validationing(splits_res, error_msg)

    def logging_dimentions_validation_res(
        self,
        splits,
        supported_ext: list[str],
        expected_ratio: float,
    ) -> None:
        val_result = self.execute_dimensions_validation(
            splits, supported_ext, expected_ratio
        )
        type_of_val = "dementions"
        self.logging_blank(val_result, type_of_val)

    def execute_channels_validation(
        self,
        splits,
        supported_ext: list[str],
        expected_channels: int,
    ):
        splits_res = self.executig_template(
            splits,
            self.channels_validation,
            supported_images_extention=supported_ext,
            expected_channels=expected_channels,
        )
        error_msg = "invalid channels"
        return self.checking_validationing(splits_res, error_msg)

    def logging_channels_validation_res(
        self,
        splits_res,
        supported_ext: list[str],
        expected_channels: int,
    ) -> None:
        val_result = self.execute_channels_validation(
            splits_res, supported_ext, expected_channels
        )
        type_of_val = "channels"
        self.logging_blank(val_result, type_of_val)

    def execute_images_dtype_validation(
        self,
        splits,
        supported_ext: list[str],
        expected_dtype: np.dtype,
    ):
        splits_res = self.executig_template(
            splits,
            self.images_dtype_validation,
            supported_images_extention=supported_ext,
            expected_dtype=expected_dtype,
        )
        error_msg = "invalid data type"
        return self.checking_validationing(splits_res, error_msg)

    def logging_image_dtype_valiadtion_res(
        self,
        splits_res,
        supported_ext: list[str],
        expected_dtype: np.dtype,
    ) -> None:
        val_result = self.execute_images_dtype_validation(
            splits_res, supported_ext, expected_dtype
        )
        type_of_val = "dtype"
        self.logging_blank(val_result, type_of_val)

    def execute_color_formats_validation(
        self,
        splits,
        supported_ext: list[str],
        color_formats: str,
    ):
        splits_res = self.executig_template(
            splits,
            self.color_formats_validation,
            supported_images_extention=supported_ext,
            expected_color_format=color_formats,
        )
        error_msg = "wrong color format"
        return self.checking_validationing(splits_res, error_msg)

    def logging_color_formats_validation_res(
        self,
        splits_res,
        supported_ext: list[str],
        color_format: str,
    ) -> None:
        val_res = self.execute_color_formats_validation(
            splits_res, supported_ext, color_format
        )
        val_type = "color format"
        self.logging_blank(val_res, val_type)


if __name__ == "__main__":
    splits = {"train": train_set_path, "test": test_set_path}
    supported_img_ext = [".jpg"]
    expected_ratio = 1.7777777777777777
    channels_num = 3
    img_dtype = np.uint8
    expected_color_format = "RGB"

    img_val = Execute_Images_Validation(splits, supported_img_ext)
    img_val.logging_readableness_image_validation_res(splits, supported_img_ext)
    img_val.logging_dimentions_validation_res(splits, supported_img_ext, expected_ratio)
    img_val.logging_channels_validation_res(splits, supported_img_ext, channels_num)
    img_val.logging_image_dtype_valiadtion_res(splits, supported_img_ext, img_dtype)
    img_val.logging_color_formats_validation_res(
        splits, supported_img_ext, expected_color_format
    )
