from src.vehicale_detection_tracing.data.execute_validation.pattern import (
    Validation_Template,
)
from src.vehicale_detection_tracing.data.validation.splits import path_validate
from src.vehicale_detection_tracing.data.data_paths import train_set_path, test_set_path


class Execute_Path_Validation(Validation_Template):
    def execute_path_validation(self, splits):
        splits_res = self.executig_template(splits, path_validate)
        error_msg = "invalid dataset path"
        return self.checking_validationing(splits_res, error_msg)

    def logging_path_validation_res(self, splits) -> None:
        val_result = self.execute_path_validation(splits)
        val_type = "path splits"
        self.logging_blank(val_result, val_type)


if __name__ == "__main__":
    splits = {"train": train_set_path, "test": test_set_path}
    path_val = Execute_Path_Validation()
    path_val.logging_path_validation_res(splits)
