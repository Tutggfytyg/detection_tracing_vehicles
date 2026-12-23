from src.vehicale_detection_tracing.data.validation.duplicates import (
    Duplicates_Validation,
)
from src.vehicale_detection_tracing.data.execute_validation.pattern import (
    Validation_Template,
)
from src.vehicale_detection_tracing.data.execute_validation.duplicates_pattern import (
    Duplicates_Validation_Template,
)
from src.vehicale_detection_tracing.data.data_paths import train_set_path, test_set_path


class Execute_Duplicated_Validation(
    Duplicates_Validation, Validation_Template, Duplicates_Validation_Template
):
    def __init__(self, splits, supported_extention: str) -> None:
        super().__init__()
        self.total_in_splits = self.executig_template(
            splits, self.get_total_num_of_files, supported_expention=supported_extention
        )

    def execute_duplicates_validation(self, splits, file_extention: str):
        splits_hash_path_pairs = self.executig_template(
            splits, self.create_hash_map, file_extention=file_extention
        )

        return self.duplicates_checking_validation(splits_hash_path_pairs)

    def logging_execute_duplicates_validation(
        self, splits_res, file_extention: str, val_type: str
    ) -> None:
        val_res = self.execute_duplicates_validation(splits_res, file_extention)
        self.logging_blank(val_res, val_type)


if __name__ == "__main__":
    splits = {"train": train_set_path, "test": test_set_path}
    supported_img_extention = ".jpg"
    suppotred_annot_ext = ".csv"
    img_val_type = "images duplicates"
    annot_val_type = "annotation duplicates"
    duplicates_img_val = Execute_Duplicated_Validation(splits, supported_img_extention)
    duplicates_img_val.logging_execute_duplicates_validation(
        splits, supported_img_extention, img_val_type
    )
    duplicates_annot_val = Execute_Duplicated_Validation(splits, suppotred_annot_ext)
    duplicates_annot_val.logging_execute_duplicates_validation(
        splits, suppotred_annot_ext, annot_val_type
    )
