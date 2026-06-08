import torch
import torch.nn as nn
import numpy as np
from sklearn.preprocessing import StandardScaler


class ANFC(nn.Module):
    def __init__(self):
        super().__init__()
        self.lstm = nn.LSTM(input_size=4, hidden_size=64, batch_first=True)
        self.fc = nn.Linear(64, 2)

    def forward(self, x):
        out, _ = self.lstm(x)
        out = out[:, -1, :]
        return self.fc(out)


def create_sequences(df, seq_length=1):
    features = df[["cpu", "memory", "disk", "latency"]].values
    labels = df["label"].values

    scaler = StandardScaler()
    features = scaler.fit_transform(features)

    X, y = [], []

    for i in range(len(features) - seq_length):
        X.append(features[i:i+seq_length])
        y.append(labels[i+seq_length])

    return np.array(X), np.array(y), scaler