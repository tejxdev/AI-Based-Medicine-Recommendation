import pandas as pd
import pickle

# Load model and features
model = pickle.load(open("model.pkl", "rb"))
feature_cols = pickle.load(open("features.pkl", "rb"))

# Load training data
_data = pd.read_csv("dataset/dataset.csv").fillna("")
X_train = _data.drop("Disease", axis=1)

# Test 1: Empty symptoms (this might be what causes Acne)
print("Test 1: Empty symptoms")
selected = []
row = {f"Symptom_{i}": selected[i - 1] if i - 1 < len(selected) else "" for i in range(1, 18)}
test_df = pd.DataFrame([row]).fillna("")
combined_df = pd.concat([X_train, test_df], ignore_index=True)
combined_encoded = pd.get_dummies(combined_df, prefix_sep="=")
test_encoded = combined_encoded.iloc[-1:].copy()
for col in feature_cols:
    if col not in test_encoded.columns:
        test_encoded[col] = 0
test_encoded = test_encoded[feature_cols]
pred = model.predict(test_encoded)[0]
print(f"Prediction with empty symptoms: {pred}\n")

# Test 2: Random single symptom
print("Test 2: Single symptom 'headache'")
selected = ["headache"]
row = {f"Symptom_{i}": selected[i - 1] if i - 1 < len(selected) else "" for i in range(1, 18)}
test_df = pd.DataFrame([row]).fillna("")
combined_df = pd.concat([X_train, test_df], ignore_index=True)
combined_encoded = pd.get_dummies(combined_df, prefix_sep="=")
test_encoded = combined_encoded.iloc[-1:].copy()
for col in feature_cols:
    if col not in test_encoded.columns:
        test_encoded[col] = 0
test_encoded = test_encoded[feature_cols]
pred = model.predict(test_encoded)[0]
print(f"Prediction with 'headache': {pred}\n")

# Test 3: Check what a real Acne case looks like
print("Test 3: Acne symptoms from training data")
acne_row = _data[_data["Disease"] == "Acne"].iloc[0]
print(f"Acne row: {acne_row[1:].tolist()}")
selected = [s.strip() for s in acne_row[1:].tolist() if isinstance(s, str) and s.strip()]
print(f"Selected: {selected}")
row = {f"Symptom_{i}": selected[i - 1] if i - 1 < len(selected) else "" for i in range(1, 18)}
test_df = pd.DataFrame([row]).fillna("")
combined_df = pd.concat([X_train, test_df], ignore_index=True)
combined_encoded = pd.get_dummies(combined_df, prefix_sep="=")
test_encoded = combined_encoded.iloc[-1:].copy()
for col in feature_cols:
    if col not in test_encoded.columns:
        test_encoded[col] = 0
test_encoded = test_encoded[feature_cols]
pred = model.predict(test_encoded)[0]
print(f"Prediction with actual Acne symptoms: {pred}\n")
