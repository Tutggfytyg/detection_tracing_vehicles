from pathlib import Path
from src.vehicale_detection_tracing.data.data_paths import train_set_path, test_set_path
from src.vehicale_detection_tracing.data.validation.annotations import (
    Annotation_validation,
)
from src.vehicale_detection_tracing.data.execute_validation.pattern import (
    Validation_Template,
)


class Execute_Annotations_Validation(Annotation_validation, Validation_Template):
    def __init__(self, splits, annotation_formats: list[str]) -> None:
        super().__init__()
        for split_name, split_dir in splits.items():
            self.total_in_splits[split_name] = self.total_num_of_annotations(
                split_dir, annotation_formats
            )

    def execute_annotation_readableness_validation(
        self, splits, annotation_formats: list[str]
    ):
        splits_res = self.executig_template(
            splits,
            self.annotation_readableness_validation,
            annotation_formats=annotation_formats,
        )
        error_msg = "unreadable annotation"
        return self.checking_validationing(splits_res, error_msg)

    def logging_execute_annotation_readableness_validation_res(
        self, splits, annotation_formats: list[str]
    ) -> None:
        val_res = self.execute_annotation_readableness_validation(
            splits, annotation_formats
        )
        val_type = "annotation readableness"
        self.logging_blank(val_res, val_type)

    def execute_annotation_schema_misisng_column_validation(
        self,
        splits,
        annotation_formats: list[str],
        expected_columns: set[str],
    ):
        splits_res = self.executig_template(
            splits,
            self.annotation_schema_misisng_column_validation,
            annotation_formats=annotation_formats,
            expected_columns=expected_columns,
        )
        error_msg = "missing annotation column"
        return self.checking_validationing(splits_res, error_msg)

    def logging_execute_annotation_schema_misisng_column_validation_res(
        self,
        splits,
        annotation_formats: list[str],
        expected_columns: set[str],
    ) -> None:
        val_res = self.execute_annotation_schema_misisng_column_validation(
            splits, annotation_formats, expected_columns
        )
        val_type = "annotation columns missing"
        self.logging_blank(val_res, val_type)

    def execute_annotation_schema_unexpected_column_validation(
        self,
        splits,
        annotation_formats: list[str],
        expected_columns: set[str],
    ):
        splits_res = self.executig_template(
            splits,
            self.annotation_schema_unexpected_column_validation,
            annotation_formats=annotation_formats,
            expected_columns=expected_columns,
        )
        error_msg = "unexpected annotation column"
        return self.checking_validationing(splits_res, error_msg)

    def logging_execute_annotation_schema_unexpected_column_validation_res(
        self,
        splits,
        annotation_formats: list[str],
        expected_columns: set[str],
    ) -> None:
        val_res = self.execute_annotation_schema_unexpected_column_validation(
            splits, annotation_formats, expected_columns
        )
        val_type = "unexpected annotation columns"
        self.logging_blank(val_res, val_type)

    def execute_image_to_annotation_correspondence_validation(
        self,
        splits,
        annotation_formats: list[str],
        column_name,
        supported_images_extentions: list[str],
    ):
        splits_res = self.executig_template(
            splits,
            self.image_to_annotation_correspondence_validation,
            annotation_formats=annotation_formats,
            target_column_name=column_name,
            supported_images_extentions=supported_images_extentions,
        )
        error_msg = "not correspondence annotation"
        return self.checking_validationing(splits_res, error_msg)

    def logging_execute_image_to_annotation_correspondence_validation_res(
        self,
        splits,
        annotation_formats: list[str],
        column_name: str,
        supported_images_extentions: list[str],
    ) -> None:
        val_res = self.execute_image_to_annotation_correspondence_validation(
            splits,
            annotation_formats,
            column_name,
            supported_images_extentions,
        )
        val_type = "annotation correspondence"
        self.logging_blank(val_res, val_type)

    def execute_annotataion_bbox_validation(
        self, splits, annotation_formats: list[str]
    ):
        splits_res = self.executig_template(
            splits,
            self.annotataion_bbox_validation,
            annotation_formats=annotation_formats,
        )

        error_msg = "invalid bounding box"
        return self.checking_validationing(splits_res, error_msg)

    def logging_execute_annotataion_bbox_validation_res(
        self, splits, annotation_formats: list[str]
    ) -> None:
        val_res = self.execute_annotataion_bbox_validation(splits, annotation_formats)
        val_type = "annotation bounding boxs"
        self.logging_blank(val_res, val_type)

    def execute_annotation_classses_validation(
        self,
        splits,
        annotation_formats: list[str],
        expected_classes: list[str],
    ):
        splits_res = self.executig_template(
            splits,
            self.annotation_classses_validation,
            annotation_formats=annotation_formats,
            expected_classes=expected_classes,
        )

        error_msg = "invalid annotaion classes"
        return self.checking_validationing(splits_res, error_msg)

    def logging_execute_annotation_classses_validation_res(
        self,
        splits,
        annotation_formats: list[str],
        expected_classes: list[str],
    ) -> None:
        val_res = self.execute_annotation_classses_validation(
            splits, annotation_formats, expected_classes
        )
        val_type = "annotation classes"
        self.logging_blank(val_res, val_type)


if __name__ == "__main__":
    splits = {"train": train_set_path, "test": test_set_path}
    expected_classes = ["vehicle", "ignored"]
    annotation_formats = [".csv"]
    supported_img_ext = [".jpg"]
    column_name = "filename"
    expected_columns = {
        "filename",
        "width",
        "height",
        "class",
        "xmin",
        "ymin",
        "xmax",
        "ymax",
        "confidence",
        "target_id",
    }
    annot_val = Execute_Annotations_Validation(splits, annotation_formats)
    annot_val.logging_execute_annotation_readableness_validation_res(
        splits, annotation_formats
    )
    annot_val.logging_execute_annotation_schema_misisng_column_validation_res(
        splits, annotation_formats, expected_columns
    )
    annot_val.logging_execute_annotation_schema_unexpected_column_validation_res(
        splits, annotation_formats, expected_columns
    )
    annot_val.logging_execute_image_to_annotation_correspondence_validation_res(
        splits,
        annotation_formats,
        column_name,
        supported_img_ext,
    )
    annot_val.logging_execute_annotataion_bbox_validation_res(
        splits, annotation_formats
    )
    annot_val.logging_execute_annotation_classses_validation_res(
        splits, annotation_formats, expected_classes
    )
