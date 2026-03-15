import pandas as pd

# Get all unique diseases
data = pd.read_csv('dataset/dataset.csv')
diseases = data['Disease'].unique()
print("Unique diseases in dataset:")
for d in sorted(diseases):
    print(f"  '{d}'")
print(f"\nTotal: {len(diseases)}")
