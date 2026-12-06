import sys
import tempfile
from pathlib import Path
import pytest
import numpy as np
import pandas as pd
import polars as pl

# Add backend root to sys.path
project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from src.config.paths import (
    PROJECT_ROOT,
    DATA_DIR,
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    EXTERNAL_DATA_DIR,
    MODELS_DIR,
    REPORTS_DIR,
    RESULTS_DIR,
    FORECASTS_DIR,
    OPTIMIZATION_DIR,
    TESTING_DIR,
)


class TestPaths:
    """Test configuration paths."""

    def test_project_root_is_directory(self):
        assert PROJECT_ROOT.is_dir()
        assert (PROJECT_ROOT / "src").exists()

    def test_data_dirs_are_children(self):
        assert DATA_DIR.parent == PROJECT_ROOT
        assert RAW_DATA_DIR.parent == DATA_DIR
        assert PROCESSED_DATA_DIR.parent == DATA_DIR
        assert EXTERNAL_DATA_DIR.parent == DATA_DIR

    def test_model_dirs_are_children(self):
        assert MODELS_DIR.parent == PROJECT_ROOT
        assert REPORTS_DIR.parent == PROJECT_ROOT
        assert RESULTS_DIR.parent == PROJECT_ROOT

    def test_results_subdirs(self):
        assert FORECASTS_DIR.parent == RESULTS_DIR
        assert OPTIMIZATION_DIR.parent == RESULTS_DIR

    def test_testing_dir_is_child(self):
        assert TESTING_DIR.parent == PROJECT_ROOT

    def test_paths_are_absolute(self):
        for p in [PROJECT_ROOT, DATA_DIR, RAW_DATA_DIR, MODELS_DIR]:
            assert p.is_absolute()