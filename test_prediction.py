import pandas as pd
import pickle

# Load model and features
model = pickle.load(open("model.pkl", "rb"))
feature_cols = pickle.load(open("features.pkl", "rb"))

print(f"Model loaded: {model}")
print(f"Number of features in model: {len(feature_cols)}")
print(f"First 20 features: {feature_cols[:20]}")

# Load training data
_data = pd.read_csv("dataset/dataset.csv").fillna("")
X_train = _data.drop("Disease", axis=1)
y_train = _data["Disease"]

print(f"\nTraining data shape: {X_train.shape}")
print(f"Training data columns: {X_train.columns.tolist()}")

# Test with actual training data encoded
X_train_encoded = pd.get_dummies(X_train, prefix_sep="=")
print(f"\nTraining data after encoding shape: {X_train_encoded.shape}")
print(f"Training data encoded columns count: {len(X_train_encoded.columns)}")
print(f"First 20 encoded columns: {X_train_encoded.columns.tolist()[:20]}")

# Check if columns match
print(f"\nDo feature_cols match encoded columns? {set(feature_cols) == set(X_train_encoded.columns)}")

# Test prediction with first training sample
test_sample = X_train_encoded.iloc[:1][feature_cols]
pred = model.predict(test_sample)
print(f"\nPrediction for first training sample: {pred[0]}")
print(f"Actual first training label: {y_train.iloc[0]}")
