from pathlib import Path
from typing import Any

import joblib  # pyright: ignore[reportMissingTypeStubs]
import lightgbm as lgb
import numpy as np
import pandas as pd
from numpy.typing import NDArray

from src.utils.logger import get_logger

logger = get_logger(__name__)


class BaselineModel:
    def __init__(self, params: dict[str, Any] | None = None) -> None:  # pyright: ignore[reportExplicitAny]
        self.params: dict[str, Any] = params or {  # pyright: ignore[reportExplicitAny]
            'objective': 'regression',
            'metric': 'rmse',
            'boosting_type': 'gbdt',
            'learning_rate': 0.05,
            'num_leaves': 31,
            'feature_fraction': 0.9,
            'bagging_fraction': 0.8,
            'bagging_freq': 5,
            'verbose': -1,
            'n_jobs': -1,
            'seed': 42,
        }
        self.model: lgb.Booster | None = None

    def train(
        self,
        X_train: NDArray[np.floating] | pd.DataFrame,  # noqa: N803
        y_train: NDArray[np.floating] | pd.Series,
        X_val: NDArray[np.floating] | pd.DataFrame,  # noqa: N803
        y_val: NDArray[np.floating] | pd.Series,
    ) -> None:
        """
        Trains the LightGBM model with early stopping.
        """
        logger.info('Preparing LightGBM datasets...')
        train_set = lgb.Dataset(X_train, label=y_train)
        val_set = lgb.Dataset(X_val, label=y_val, reference=train_set)

        logger.info('Starting training...')
        booster: lgb.Booster = lgb.train(  # pyright: ignore[reportUnknownMemberType]
            self.params,
            train_set,
            num_boost_round=1000,
            valid_sets=[train_set, val_set],
            callbacks=[
                lgb.early_stopping(stopping_rounds=50),
                lgb.log_evaluation(period=50),
            ],
        )
        self.model = booster
        logger.info('Training complete.')

    def predict(
        self,
        X: NDArray[np.floating] | pd.DataFrame,  # noqa: N803
    ) -> NDArray[np.floating]:
        if self.model is None:
            raise RuntimeError('Model not trained yet. Call train() first.')
        result = self.model.predict(X)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

        return result  # pyright: ignore[reportUnknownVariableType, reportReturnType]

    def save(self, path: Path) -> None:
        logger.info(f'Saving model to {path}')
        _ = joblib.dump(self.model, path)  # pyright: ignore[reportUnknownMemberType, reportUnknownVariableType]

    def load(self, path: Path) -> None:
        logger.info(f'Loading model from {path}')
        self.model = joblib.load(path)  # pyright: ignore[reportUnknownMemberType]
