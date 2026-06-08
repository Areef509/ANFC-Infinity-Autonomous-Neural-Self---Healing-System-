import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report

# Load dataset
df = pd.read_csv("incidents.csv")

X = df[["cpu", "memory", "disk", "latency", "logs"]]
y = df["label"]

# Features
preprocess = ColumnTransformer([
    ("num", StandardScaler(), ["cpu", "memory", "disk", "latency"]),
    ("txt", TfidfVectorizer(), "logs")
])

# Model
model = Pipeline([
    ("prep", preprocess),
    ("clf", RandomForestClassifier(
        n_estimators=200,
        random_state=42
    ))
])

# Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train
model.fit(X_train, y_train)

# Test
pred = model.predict(X_test)

print(classification_report(y_test, pred))

# Save model
joblib.dump(model, "rootcause_model.pkl")

print("✅ Model saved as rootcause_model.pkl")