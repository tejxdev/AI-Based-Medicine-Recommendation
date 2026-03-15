import pandas as pd

# Load training data
_data = pd.read_csv("dataset/dataset.csv").fillna("")

# Extract symptoms the same way app.py does
symptom_cols = [f"Symptom_{i}" for i in range(1, 18)]
all_symptoms = set()
for col in symptom_cols:
    all_symptoms.update([s.strip() for s in _data[col].unique() if isinstance(s, str) and s.strip()])

symptom_list = sorted(all_symptoms)

print(f"Total symptoms in list: {len(symptom_list)}")
print(f"\nFirst 30 symptoms:\n{symptom_list[:30]}")

# Now check a few symptoms to see if they have the right format
print(f"\nChecking for 'chills' in symptom_list: {'chills' in symptom_list}")
print(f"Checking for ' chills' in symptom_list: {' chills' in symptom_list}")

# Show all variations of "chills" if any
chills_variations = [s for s in symptom_list if 'chill' in s.lower()]
print(f"\nChills variations: {chills_variations}")

# Check what's actually in the raw data
print(f"\nRaw data sample (first 5 rows, Symptom_1 column):")
print(_data["Symptom_1"].head(5).tolist())
