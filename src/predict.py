import pandas as pd
import joblib

# Load model & scaler
model = joblib.load("models/model.pkl")
scaler = joblib.load("models/scaler.pkl")

# Load test set
test = pd.read_csv("data/TestSet.csv")
sub = pd.read_csv("data/SampleSubmission.csv")
mask = pd.read_csv("data/TargetPred_To_Keep.csv")

# Load training feature names
train_features = joblib.load("models/train_features.pkl")

# Align test features
for col in train_features:
    if col not in test.columns:
        test[col] = 0
X_test = test[train_features]

# Scale features
X_test_scaled = scaler.transform(X_test)

# Predict
preds = model.predict(X_test_scaled)  # shape = (n_samples, n_targets)

# Ensure preds shape matches submission columns
n_targets = sub.shape[1] - 1  # ignore ID column
if preds.shape[1] != n_targets:
    preds = preds[:, :n_targets]  # trim extra columns if any

# Assign predictions
sub.iloc[:,1:] = preds

# Apply mask safely
sub.iloc[:,1:] = sub.iloc[:,1:] * mask.iloc[:,1:].values

# Save submission
sub.to_csv("submission.csv", index=False)
print("✅ submission.csv created")