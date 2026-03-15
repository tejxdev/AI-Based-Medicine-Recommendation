import pickle
import pandas as pd

# Load all data
feature_cols = pickle.load(open("features.pkl", "rb"))
symptom_feature_map = pickle.load(open("symptom_feature_map.pkl", "rb"))

# Print exact feature names with repr to see any spaces
print("Checking for spaces in feature names:")
test_features = ['Symptom_2=skin_rash', 'Symptom_3=chills']
for feat in test_features:
    if feat in feature_cols:
        print(f"{feat} -> FOUND (exact match)")
    else:
        print(f"{feat} -> NOT FOUND (trying to find closest)")
        matches = [f for f in feature_cols if 'skin_rash' in f or 'chills' in f]
        print(f"  Matches: {matches}")

print("\n\nChecking actual feature names from symptom_feature_map values:")
sample_features = list(symptom_feature_map.values())[:5]
for feat in sample_features:
    print(f"repr: {repr(feat)}")
    print(f"in feature_cols: {feat in feature_cols}")
    print()
