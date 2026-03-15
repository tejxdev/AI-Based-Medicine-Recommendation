import pandas as pd
import pickle

# Load model, features, and symptom map
model = pickle.load(open("model.pkl", "rb"))
feature_cols = pickle.load(open("features.pkl", "rb"))
symptom_feature_map = pickle.load(open("symptom_feature_map.pkl", "rb"))

# Load training data
_data = pd.read_csv("dataset/dataset.csv").fillna("")

def predict_disease(selected):
    """Helper function to predict disease from selected symptoms"""
    feature_dict = {col: 0 for col in feature_cols}
    
    for symptom in selected:
        if symptom in symptom_feature_map:
            feature_name = symptom_feature_map[symptom]
            if feature_name in feature_dict:
                feature_dict[feature_name] = 1
    
    test_df = pd.DataFrame([feature_dict])[feature_cols]
    pred = model.predict(test_df)[0]
    return pred

# Test 1: Acne symptoms
print("Test 1: Acne symptoms from training data")
acne_row = _data[_data["Disease"] == "Acne"].iloc[0]
print(f"Acne row: {acne_row[1:].tolist()}")
selected = [s.strip() for s in acne_row[1:].tolist() if isinstance(s, str) and s.strip()]
print(f"Selected: {selected}")
pred = predict_disease(selected)
print(f"Prediction: {pred}\n")

# Test 2: Malaria symptoms
print("Test 2: Malaria symptoms from training data")
malaria_row = _data[_data["Disease"] == "Malaria"].iloc[0]
print(f"Malaria row: {malaria_row[1:].tolist()}")
selected = [s.strip() for s in malaria_row[1:].tolist() if isinstance(s, str) and s.strip()]
print(f"Selected: {selected}")
pred = predict_disease(selected)
print(f"Prediction: {pred}\n")

# Test 3: Get disease names and test a few
print("Test 3: Testing various diseases")
disease_counts = _data["Disease"].value_counts()
test_diseases = disease_counts.head(5).index.tolist()
for disease in test_diseases:
    disease_row = _data[_data["Disease"] == disease].iloc[0]
    selected = [s.strip() for s in disease_row[1:].tolist() if isinstance(s, str) and s.strip()]
    if selected:
        pred = predict_disease(selected)
        status = "✓" if pred == disease else "✗"
        print(f"{status} {disease:30s} -> Predicted:  {pred}")
