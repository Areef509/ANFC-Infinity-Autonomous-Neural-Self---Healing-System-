import pandas as pd
from sklearn.preprocessing import StandardScaler
import torch
import torch.nn as nn
import joblib
import mlflow
import mlflow.pytorch

from anfc_model import ANFC

# Load data
df = pd.read_csv('logs/server_logs.csv')

# Features
X = df[['cpu', 'memory', 'disk', 'latency']].values
y = df['label'].values

# Scale
scaler = StandardScaler()
X = scaler.fit_transform(X)

# Save scaler
joblib.dump(scaler, "models/scaler.pkl")

# Convert to tensor
X = torch.tensor(X, dtype=torch.float32)
X = X.unsqueeze(1)  # (batch, seq_len=1, features=4)

y = torch.tensor(y, dtype=torch.long)

# Model
model = ANFC()
criterion = nn.CrossEntropyLoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.001)

# Training
epochs = 5

for epoch in range(epochs):
    outputs = model(X)
    loss = criterion(outputs, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    print(f"Epoch {epoch+1}, Loss: {loss.item()}")

# Accuracy
_, predicted = torch.max(outputs, 1)
accuracy = (predicted == y).sum().item() / len(y)

# MLflow logging
with mlflow.start_run():
    mlflow.log_metric("accuracy", accuracy)
    mlflow.pytorch.log_model(model, "model")

torch.save(model.state_dict(), "models/model.pth")
print("Training complete. Accuracy:", accuracy)
