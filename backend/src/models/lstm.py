import torch.nn as nn
from torch import Tensor


class M5LSTM(nn.Module):
    hidden_dim: int
    num_layers: int
    lstm: nn.LSTM
    fc: nn.Linear

    def __init__(
        self,
        num_features: int,
        hidden_dim: int = 64,
        num_layers: int = 2,
        dropout: float = 0.2,
    ) -> None:
        """
        Standard LSTM for Time Series Forecasting.
        """
        super().__init__()  # pyright: ignore[reportUnknownVariableType]

        self.hidden_dim = hidden_dim
        self.num_layers = num_layers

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
        # Maps the final hidden state to a single sales prediction
        self.fc = nn.Linear(hidden_dim, 1)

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

        # Decode the hidden state of the last time step
        prediction = self.fc(last_time_step)  # Shape: (batch_size, 1)  # pyright: ignore[reportAny]

        return prediction.squeeze()  # Return flat vector  # pyright: ignore[reportAny]
