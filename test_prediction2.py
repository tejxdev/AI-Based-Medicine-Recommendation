import pandas as pd
import pickle

# Load model and features
model = pickle.load(open("model.pkl", "rb"))
feature_cols = pickle.load(open("features.pkl", "rb"))

# Load training data
_data = pd.read_csv("dataset/dataset.csv").fillna("")
X_train = _data.drop("Disease", axis=1)

# Test with some actual diagnosis symptoms from training data
# Let's pick a row with Malaria and see if we can predict it
malaria_row = _data[_data["Disease"] == "Malaria"].iloc[0]
print(f"Malaria row symptoms:\n{malaria_row[1:].tolist()}")

# Simulate user selecting those symptoms
selected = [s.strip() for s in malaria_row[1:].tolist() if isinstance(s, str) and s.strip()]
print(f"\nSelected symptoms: {selected}")

# Process same way as in app.py
row = {f"Symptom_{i}": selected[i - 1] if i - 1 < len(selected) else "" for i in range(1, 18)}
print(f"\nTest row structure: {row}")

test_df = pd.DataFrame([row]).fillna("")
print(f"Test DF:\n{test_df}")

# Combine and encode
combined_df = pd.concat([X_train, test_df], ignore_index=True)
combined_encoded = pd.get_dummies(combined_df, prefix_sep="=")
test_encoded = combined_encoded.iloc[-1:].copy()

print(f"\nTest encoded shape before alignment: {test_encoded.shape}")

# Align columns
for col in feature_cols:
    if col not in test_encoded.columns:
        test_encoded[col] = 0

test_encoded = test_encoded[feature_cols]
print(f"Test encoded shape after alignment: {test_encoded.shape}")

prediction = model.predict(test_encoded)[0]
print(f"\nPrediction: {prediction}")
print(f"Expected: Malaria")
