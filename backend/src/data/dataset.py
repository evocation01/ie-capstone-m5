from typing import Final

import numpy as np
import polars as pl
import torch
from numpy.typing import NDArray
from torch.utils.data import Dataset

from src.utils.logger import get_logger

logger = get_logger(__name__)


class M5Dataset(Dataset[tuple[torch.Tensor, torch.Tensor]]):
    """Custom PyTorch Dataset for M5 Forecasting."""

    def __init__(
        self, data: pl.DataFrame, seq_len: int = 90, horizon: int = 28
    ) -> None:
        """
        Custom PyTorch Dataset for M5 Forecasting.

        Args:
            data (pl.DataFrame): The feature-rich dataframe.
            seq_len (int): Lookback window size (how many past days to feed the LSTM).
            horizon (int): Forecast horizon (how many future days to predict).
        """
        self.seq_len: Final[int] = seq_len
        self.horizon: Final[int] = horizon

        # 1. Pre-process Data for fast indexing
        # We need to group data by time series ID (item_id + store_id)
        # To make this fast, we sort by ID and Date, then convert to numpy arrays.
        # Pandas/Numpy indexing is faster than Polars for random access in __getitem__

        logger.info('Converting Polars to Numpy for Dataset (this takes RAM)...')

        # Select only necessary columns
        # We assume features are already numerical/categorical encoded
        # Features: Lags, Price, Calendar
        self.feature_cols: Final[list[str]] = [
            c for c in data.columns if c not in ['sales', 'date', 'id']
        ]
        self.target_col: Final[str] = 'sales'

        # Convert to numpy for speed
        # Note: This puts the WHOLE dataset in RAM as numpy arrays.
        # If 30GB is tight, we might need a more complex memory-mapped approach later.
        self.X: Final[NDArray[np.float32]] = (
            data.select(self.feature_cols).to_numpy().astype(np.float32)
        )
        self.y: Final[NDArray[np.float32]] = (
            data.select(self.target_col).to_numpy().astype(np.float32)
        )

        # We need to know where each time series starts and ends
        # Since we sorted by ID + Date in make_features.py, we can find indices easily
        # Let's get the count of days per series
        # Assuming all series have same length (1913 days)
        series_ids = data.select('id').to_series()
        unique_ids = series_ids.unique()
        self.num_series: Final[int] = len(unique_ids)
        self.series_len: Final[int] = len(data) // self.num_series

        logger.info(
            f'Dataset Ready. Series: {self.num_series}, Length per series: {self.series_len}'
        )

    def __len__(self):
        # How many valid sequences can we create?
        # For each series, we can start a sequence from index 'seq_len' up to the end - horizon
        valid_starts_per_series = self.series_len - self.seq_len - self.horizon + 1
        return valid_starts_per_series * self.num_series

    def __getitem__(self, idx: int) -> tuple[torch.Tensor, torch.Tensor]:  # pyright: ignore[reportImplicitOverride]
        """
        Returns a tuple (x_seq, y_target)
        idx is a flat index from 0 to len(dataset).
        We need to map this flat index to a specific (series_id, time_step).
        """
        # Map flat index to series_idx and time_idx
        # How many valid sequences are in one series?
        valid_len = self.series_len - self.seq_len - self.horizon + 1

        series_idx = idx // valid_len
        time_offset = idx % valid_len

        # Calculate the absolute start row in the big X matrix
        # Start of this series + offset
        start_row = (series_idx * self.series_len) + time_offset
        end_row = start_row + self.seq_len

        # Get the sequence
        x_seq: NDArray[np.float32] = self.X[
            start_row:end_row
        ]  # Shape: (seq_len, num_features)

        # Target is the next 'horizon' values after the sequence
        target_start = end_row
        target_end = target_start + self.horizon

        # Safety check
        if target_end > len(self.y):
            target_end = len(self.y)
            target_start = target_end - self.horizon

        y_target: NDArray[np.float32] = self.y[
            target_start:target_end
        ]  # Shape: (horizon,)

        return torch.tensor(x_seq), torch.tensor(y_target)
