from src.vehicale_detection_tracing.data.validation.files import Files_validation
from pathlib import Path
from src.vehicale_detection_tracing.data.data_paths import train_set_path, test_set_path
from src.vehicale_detection_tracing.data.execute_validation.pattern import (
    Validation_Template,
)


class Execute_Files_validation(Files_validation, Validation_Template):
    def __init__(self, splits) -> None:
        super().__init__()
        for split_name, split_dir in splits.items():
            self.total_in_splits[split_name] = self.num_of_total_files(split_dir)

    def execute_file_extensions_validation(
        self, splits, supported_extentions: list[str]
    ):
        split_res = self.executig_template(
            splits,
            self.validate_file_extensions,
            supported_extentions=supported_extentions,
        )
        error_msg = "invalid files extention and paths"
        return self.checking_validationing(split_res, error_msg)

    def logging_file_exetentions_validation_res(
        self, splits, supported_extections: list[str]
    ) -> None:
        val_result = self.execute_file_extensions_validation(
            splits, supported_extections
        )
        val_type = "file extention"
        self.logging_blank(val_result, val_type)

    def execute_readableness_files_validation(self, splits):
        splits_res = self.executig_template(splits, self.readableness_files_validation)
        error_msg = "unreadable files"
        return self.checking_validationing(splits_res, error_msg)

    def logging_readableness_files_validation_res(self, splits) -> None:
        val_result = self.execute_readableness_files_validation(splits)
        val_type = "files readableness"
        self.logging_blank(val_result, val_type)


if __name__ == "__main__":
    splits = {"train": train_set_path, "test": test_set_path}
    supported_extentions = [".jpg", ".csv"]
    files_val = Execute_Files_validation(splits)
    files_val.logging_file_exetentions_validation_res(splits, supported_extentions)
    files_val.logging_readableness_files_validation_res(splits)
