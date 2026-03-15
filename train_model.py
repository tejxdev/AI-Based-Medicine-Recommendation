import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import pickle

# load dataset and handle missing values
data = pd.read_csv("dataset/dataset.csv").fillna("")

# target
y = data["Disease"]

# collect symptom columns
symptom_cols = [f"Symptom_{i}" for i in range(1, 18)]

# for each row, build list of symptoms present
samples = data[symptom_cols].apply(lambda row: [s.strip() for s in row if isinstance(s, str) and s.strip()], axis=1)

# use MultiLabelBinarizer to create presence-based features
from sklearn.preprocessing import MultiLabelBinarizer
mlb = MultiLabelBinarizer()
X = pd.DataFrame(mlb.fit_transform(samples), columns=mlb.classes_)

# train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y)

# save artifacts
pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(X.columns.tolist(), open("features.pkl", "wb"))
pickle.dump(mlb.classes_.tolist(), open("symptom_classes.pkl", "wb"))

print("Model trained successfully")
print(f"Feature count: {len(X.columns)}")
print(f"Symptom classes: {len(mlb.classes_)}")