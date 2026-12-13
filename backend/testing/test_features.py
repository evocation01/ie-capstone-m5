import sys
from pathlib import Path

import polars as pl

project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from src.features.engineer import (
    create_date_features,
    create_lag_features,
    create_price_features,
)


def make_test_df():
    """Create a small DataFrame for testing with proper date type."""
    data = {
        'id': ['A'] * 35,
        'date': [
            '2024-01-01',
            '2024-01-02',
            '2024-01-03',
            '2024-01-04',
            '2024-01-05',
            '2024-01-06',
            '2024-01-07',
            '2024-01-08',
            '2024-01-09',
            '2024-01-10',
            '2024-01-11',
            '2024-01-12',
            '2024-01-13',
            '2024-01-14',
            '2024-01-15',
            '2024-01-16',
            '2024-01-17',
            '2024-01-18',
            '2024-01-19',
            '2024-01-20',
            '2024-01-21',
            '2024-01-22',
            '2024-01-23',
            '2024-01-24',
            '2024-01-25',
            '2024-01-26',
            '2024-01-27',
            '2024-01-28',
            '2024-01-29',
            '2024-01-30',
            '2024-01-31',
            '2024-02-01',
            '2024-02-02',
            '2024-02-03',
            '2024-02-04',
        ],
        'sales': [float(i) for i in range(35)],
        'sell_price': [10.0] * 35,
        'item_id': ['ITEM_1'] * 35,
    }
    df = pl.DataFrame(data)
    # Cast date column to Date type
    df = df.with_columns(pl.col('date').str.to_date())
    return df


class TestCreateDateFeatures:
    """Test date feature creation."""

    def test_creates_date_columns(self):
        df = create_date_features(make_test_df())
        assert 'month' in df.columns
        assert 'wday' in df.columns
        assert 'year' in df.columns
        assert 'is_weekend' in df.columns

    def test_month_value(self):
        df = create_date_features(make_test_df())
        assert df['month'][0] == 1

    def test_wday_value(self):
        # Polars weekday: ISO convention Monday=1..Sunday=7.
        # 2024-01-01 is Monday -> wday == 1
        df = create_date_features(make_test_df())
        wday = df['wday'][0]  # pyright: ignore[reportAny]
        assert isinstance(wday, int)
        assert 1 <= wday <= 7
        assert wday == 1

    def test_is_weekend_first_day(self):
        # 2024-01-01 is Monday -> is_weekend should be False (0)
        df = create_date_features(make_test_df())
        assert df['is_weekend'][0] == 0

    def test_is_weekend_saturday(self):
        df = create_date_features(make_test_df())
        # 2024-01-06 is Saturday -> weekday=6 -> is_weekend=1
        sat_idx = 5
        assert df['wday'][sat_idx] == 6
        assert df['is_weekend'][sat_idx] == 1

    def test_preserves_original_columns(self):
        df = create_date_features(make_test_df())
        assert 'id' in df.columns
        assert 'sales' in df.columns


class TestCreateLagFeatures:
    """Test lag feature creation."""

    def test_creates_lag_columns(self):
        df = create_lag_features(make_test_df())
        for lag in [7, 14, 21, 28]:
            assert f'lag_{lag}' in df.columns

    def test_creates_rolling_columns(self):
        df = create_lag_features(make_test_df())
        assert 'rolling_mean_7' in df.columns
        assert 'rolling_mean_28' in df.columns

    def test_lag_values_after_28_days(self):
        df = create_lag_features(make_test_df())
        # After 28 days, lag_7 should have values (not null)
        # For row 28 (index 28), lag_7 = sales at index 21 = 21.0
        assert df['lag_7'][28] == 21.0
        # lag_28 at row 28 = sales at index 0 = 0.0
        assert df['lag_28'][28] == 0.0


class TestCreatePriceFeatures:
    """Test price feature creation."""

    def test_adds_price_momentum(self):
        df = make_test_df()
        df = create_price_features(df, None)
        assert 'price_momentum' in df.columns

    def test_price_momentum_is_one_when_constant_price(self):
        df = make_test_df()
        df = create_price_features(df, None)
        # All prices equal -> momentum = 1
        assert (df['price_momentum'] == 1.0).all()
