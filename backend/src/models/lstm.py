import torch.nn as nn
from torch import Tensor


class M5LSTM(nn.Module):
    hidden_dim: int
    num_layers: int
    horizon: int
    lstm: nn.LSTM
    fc: nn.Linear

    def __init__(
        self,
        num_features: int,
        hidden_dim: int = 64,
        num_layers: int = 2,
        dropout: float = 0.2,
        horizon: int = 28,
    ) -> None:
        """
        Standard LSTM for Time Series Forecasting with multi-step output.

        Args:
            num_features: Number of input features per time step
            hidden_dim: LSTM hidden dimension
            num_layers: Number of LSTM layers
            dropout: Dropout between LSTM layers
            horizon: Forecast horizon (number of future steps to predict)
        """
        super().__init__()  # pyright: ignore[reportUnknownMemberType]

        self.hidden_dim = hidden_dim
        self.num_layers = num_layers
        self.horizon = horizon

        # LSTM Layer
        # input_size = number of features per time step
        self.lstm = nn.LSTM(
            input_size=num_features,
            hidden_size=hidden_dim,
            num_layers=num_layers,
            batch_first=True,
            dropout=dropout if num_layers > 1 else 0,
        )

        # Fully Connected Output Layer
        # Maps the final hidden state to 'horizon' sales predictions
        self.fc = nn.Linear(hidden_dim, horizon)

    def forward(self, x: Tensor) -> Tensor:  # pyright: ignore[reportImplicitOverride]
        # x shape: (batch_size, seq_len, num_features)

        # Initialize hidden and cell states (optional, PyTorch does this by default)
        # h0 = torch.zeros(self.num_layers, x.size(0), self.hidden_dim).to(x.device)
        # c0 = torch.zeros(self.num_layers, x.size(0), self.hidden_dim).to(x.device)

        # Forward propagate LSTM
        # out shape: (batch_size, seq_len, hidden_dim)
        out, _ = self.lstm(x)  # pyright: ignore[reportAny]

        # We only care about the output of the LAST time step
        last_time_step = out[:, -1, :]  # Shape: (batch_size, hidden_dim)  # pyright: ignore[reportAny]

        prediction: Tensor = self.fc(last_time_step)  # Shape: (batch_size, horizon)  # pyright: ignore[reportAny]

        return prediction  # Return vector of shape (batch_size, horizon)
