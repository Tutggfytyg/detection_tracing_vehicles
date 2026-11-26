import time
from datetime import timedelta
from src.logger import logger

class TrainingTimeTracker:
    def __init__(self, total_epochs: int) -> None:
        self.total_epochs = total_epochs
        self.start_time: float = 0.0
        self.epoch_start_time: float = 0.0
        self.epoch_times: list[float] = []

    def on_train_start(self, trainer) -> None:
        self.start_time = time.perf_counter()
        logger.info("Fine-tuning started.")

    def on_train_epoch_start(self, trainer) -> None:
        self.epoch_start_time = time.perf_counter()

    def on_train_epoch_end(self, trainer) -> None:
        if self.epoch_start_time is None:
            return

        epoch_time = time.perf_counter() - self.epoch_start_time
        self.epoch_times.append(epoch_time)

        completed = len(self.epoch_times)
        elapsed = time.perf_counter() - self.start_time
        average_epoch_time = sum(self.epoch_times) / completed

        remaining_epochs = self.total_epochs - completed
        estimated_remaining = average_epoch_time * remaining_epochs
        estimated_total = average_epoch_time * self.total_epochs

        current_epoch_time = timedelta(seconds=int(epoch_time))
        average_epoch_time = timedelta(seconds=int(average_epoch_time))
        elapsed_time = timedelta(seconds=int(elapsed))
        estimate_remaining = timedelta(seconds=int(estimated_remaining))
        estimate_total_time = timedelta(seconds=int(estimated_total))

        logger.info("Epoch : %s/%s", completed, self.total_epochs)
        logger.info("Current epoch time: %s", current_epoch_time)
        logger.info("Average epoch time: %s", average_epoch_time)
        logger.info("Elapsed time: %s", elapsed_time)
        logger.info("Estimated remaining: %s", estimate_remaining)
        logger.info("Estimated total time: %s", estimate_total_time)

    def on_train_end(self, trainer) -> None:
        if self.start_time is None:
            return

        total_time = time.perf_counter() - self.start_time
        timedelta_num = timedelta(seconds=int(total_time))
        logger.info("Fine-tuning completed.")
        logger.info("Total training time: %s", timedelta_num)
