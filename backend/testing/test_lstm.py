import sys
from pathlib import Path

import torch

project_root = Path(__file__).resolve().parents[1]
sys.path.append(str(project_root))

from src.models.lstm import M5LSTM


class TestM5LSTM:
    """Test the M5LSTM model."""

    def test_init_defaults(self):
        model = M5LSTM(num_features=10)
        assert model.hidden_dim == 64
        assert model.num_layers == 2
        assert hasattr(model, 'lstm')
        assert hasattr(model, 'fc')

    def test_init_custom_params(self):
        model = M5LSTM(num_features=5, hidden_dim=128, num_layers=3, dropout=0.3)
        assert model.hidden_dim == 128
        assert model.num_layers == 3

    def test_forward_shape(self):
        model = M5LSTM(num_features=8)
        batch_size = 4
        seq_len = 28
        x = torch.randn(batch_size, seq_len, 8)
        out = model(x)  # pyright: ignore[reportAny]
        # Output shape: (batch_size, horizon) = (4, 28)
        assert out.shape == (batch_size, 28)

    def test_forward_single_sample(self):
        model = M5LSTM(num_features=3)
        x = torch.randn(1, 10, 3)
        out = model(x)  # pyright: ignore[reportAny]
        # Output shape: (1, 28), numel = 28
        assert out.numel() == 28

    def test_parameters_exist(self):
        model = M5LSTM(num_features=10)
        params = list(model.parameters())
        assert len(params) > 0
        # Check LSTM params exist
        assert any(p.numel() > 1 for p in params)

    def test_eval_mode(self):
        model = M5LSTM(num_features=5)
        model.eval()
        x = torch.randn(2, 5, 5)
        out = model(x)  # pyright: ignore[reportAny]
        # Output shape: (2, 28), numel = 56
        assert out.numel() == 56

    def test_train_mode(self):
        model = M5LSTM(num_features=5)
        model.train()
        x = torch.randn(2, 5, 5)
        out = model(x)  # pyright: ignore[reportAny]
        # Output shape: (2, 28), numel = 56
        assert out.numel() == 56
