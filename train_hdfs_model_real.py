import pandas as pd
import re
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# -------------------------------
# LOAD DATA
# -------------------------------

print("📂 Loading HDFS.log...")

with open("HDFS.log", "r") as f:
    logs = f.readlines()

logs = [log.strip() for log in logs if log.strip()]

print(f"✅ Total logs: {len(logs)}")

# -------------------------------
# EXTRACT BLOCK ID
# -------------------------------

def extract_block_id(log):
    match = re.search(r'blk_-?\d+', log)
    return match.group(0) if match else None

data = []

for log in logs:
    block_id = extract_block_id(log)
    if block_id:
        data.append((block_id, log))

df_logs = pd.DataFrame(data, columns=["BlockId", "Log"])

print(f"✅ Logs with BlockId: {len(df_logs)}")

# -------------------------------
# LOAD LABELS
# -------------------------------

print("📂 Loading anomaly_label.csv...")

df_labels = pd.read_csv("anomaly_label.csv")

# Ensure correct column names
df_labels.columns = ["BlockId", "Label"]

# Convert label
df_labels["Label"] = df_labels["Label"].apply(lambda x: 1 if x == "Anomaly" else 0)

print(f"✅ Labels loaded: {len(df_labels)}")

# -------------------------------
# MERGE
# -------------------------------

df = df_logs.merge(df_labels, on="BlockId")

print(f"✅ Merged dataset: {df.shape}")

# -------------------------------
# TF-IDF
# -------------------------------

vectorizer = TfidfVectorizer(max_features=500)

X = vectorizer.fit_transform(df["Log"])
y = df["Label"]

print(f"✅ Feature shape: {X.shape}")

# -------------------------------
# TRAIN MODEL
# -------------------------------

print("🧠 Training model...")

model = LogisticRegression(max_iter=200)
model.fit(X, y)

# -------------------------------
# SAVE
# -------------------------------

joblib.dump(model, "hdfs_model.pkl")
joblib.dump(vectorizer, "tfidf_vectorizer.pkl")

print("🔥 MODEL TRAINED SUCCESSFULLY")