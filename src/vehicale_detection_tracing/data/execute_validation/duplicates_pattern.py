from pathlib import Path
from src.vehicale_detection_tracing.data.validation.duplicates import (
    Duplicates_Validation,
)
from collections import defaultdict


class Duplicates_Validation_Template:
    def __init__(self) -> None:
        self.total_in_splits = dict()

    def duplicates_checking_validation(self, splits_res):

        # hash -> set of split names where it appears
        hash_to_splits = defaultdict(list)
        for split_name, files in splits_res.items():
            for file_hash in files.values():
                hash_to_splits[file_hash].append(split_name)

        duplicates = {}
        counts = {}
        for split_name, files in splits_res.items():
            dup_paths = [
                path
                for path, file_hash in files.items()
                if len(hash_to_splits[file_hash]) > 1
            ]
            if dup_paths:
                duplicates[split_name] = dup_paths
                counts[split_name] = len(dup_paths)

        return self.is_valid_dupl_res(duplicates, counts)

    def is_valid_dupl_res(self, split_duplicates, count):

        if split_duplicates:
            return (split_duplicates, count)
        else:
            return True

    def executig_template(self, splits: dict[str, Path], method_to_execute, **kwargs):
        results = dict()
        for split_name, split_dir in splits.items():
            results[split_name] = method_to_execute(split_dir, **kwargs)

        return results
