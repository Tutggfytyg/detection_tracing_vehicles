from src.logger import logger
from pathlib import Path
import numpy as np


class Validation_Template:
    def __init__(self) -> None:
        self.total_in_splits = dict()

    def executig_template(self, splits: dict[str, Path], method_to_execute, **kwargs):
        results = dict()
        for split_name, split_dir in splits.items():
            results[split_name] = method_to_execute(split_dir, **kwargs)

        return results

    def checking_validationing(self, splits_results, error_msg: str):
        errors_in_splits = dict()

        is_valid_in_splits = dict()

        for split_name, split_res in splits_results.items():
            if isinstance(split_res, list):
                is_valid_in_splits[split_name] = False
                errors_in_splits[split_name] = [error_msg, split_res]

        length_of_failed_in_splits = dict()
        for split_name, split_errors in errors_in_splits.items():
            length_of_failed_in_splits[split_name] = len(split_errors)

        if all(is_valid_in_splits):
            return True
        else:
            val_res = (
                errors_in_splits,
                length_of_failed_in_splits,
            )
            return val_res

    def logging_blank(self, val_result, type_of_validation: str):

        if isinstance(val_result, bool):
            logger.info("%s validaiton successeful", type_of_validation)

        if isinstance(val_result, tuple):
            logger.error("%s validation failled:", type_of_validation)
            errors_in_splits, length_of_failed_in_splits = val_result
            percent_failed_in_splits = dict()
            for split_name, number_of_failed in length_of_failed_in_splits.items():
                percent_failed_in_splits[split_name] = (
                    number_of_failed / self.total_in_splits[split_name] * 100
                )

            for split_name, persent_of_failed in percent_failed_in_splits.items():
                if persent_of_failed == 0.0:
                    logger.info(
                        "%s split %s successeful", split_name, type_of_validation
                    )
                else:
                    logger.error(
                        "%s failed: %s percents", split_name, persent_of_failed
                    )

            for split_name, error_in_split in errors_in_splits.items():
                logger.error(
                    "%s %s failed in: %s",
                    type_of_validation,
                    split_name,
                    error_in_split,
                )
