import os
import joblib
import pandas as pd
from sklearn.multioutput import MultiOutputRegressor
from lightgbm import LGBMRegressor
from sklearn.preprocessing import StandardScaler
from preprocess import load_data, split_features_targets

# Ensure models directory exists
os.makedirs("models", exist_ok=True)

# 1️⃣ Load data
train, test = load_data()
X, y, target_cols = split_features_targets(train)

# 2️⃣ Prepare test features
test_ids = test["ID"].copy() if "ID" in test.columns else None
X_test = test.drop(columns=target_cols + ["ID"], errors="ignore")

# 3️⃣ Keep only numeric columns from train
numeric_cols = X.select_dtypes(include=['int64', 'float64']).columns.tolist()
X_numeric = X[numeric_cols].fillna(0)

# 4️⃣ Ensure test has the same numeric columns as train
for col in numeric_cols:
    if col not in X_test.columns:
        X_test[col] = 0
X_test_numeric = X_test[numeric_cols].fillna(0)

# 5️⃣ Impute missing targets
y = y.fillna(y.mean())

# 6️⃣ Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_numeric)
X_test_scaled = scaler.transform(X_test_numeric)

# 7️⃣ Train model
model = MultiOutputRegressor(
    LGBMRegressor(n_estimators=300, learning_rate=0.05, random_state=42)
)
model.fit(X_scaled, y)

# 8️⃣ Save model & scaler
joblib.dump(model, "models/model.pkl")
joblib.dump(scaler, "models/scaler.pkl")
# Save training features for prediction alignment
joblib.dump(X_numeric.columns.tolist(), "models/train_features.pkl")

print("✅ Model trained & saved")