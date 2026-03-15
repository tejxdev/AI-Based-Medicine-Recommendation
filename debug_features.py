import pickle

# Load symptom map
symptom_feature_map = pickle.load(open("symptom_feature_map.pkl", "rb"))
feature_cols = pickle.load(open("features.pkl", "rb"))

print(f"Total symptoms in map: {len(symptom_feature_map)}")
print(f"Total features: {len(feature_cols)}\n")

# Check some symptoms
test_symptoms = ['skin_rash', 'chills', 'vomiting', 'high_fever', 'headache']

for symptom in test_symptoms:
    if symptom in symptom_feature_map:
        feature_name = symptom_feature_map[symptom]
        is_in_cols = feature_name in feature_cols
        print(f"{symptom:20s} -> {feature_name:30s} (in cols: {is_in_cols})")
    else:
        print(f"{symptom:20s} -> NOT FOUND in symptom_feature_map")

# Check some features
print(f"\nFirst 10 features: {feature_cols[:10]}")
