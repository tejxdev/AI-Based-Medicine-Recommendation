import pandas as pd
import pickle
from sklearn.metrics import accuracy_score, classification_report

# load trained model and features
model = pickle.load(open("model.pkl", "rb"))
feature_cols = pickle.load(open("features.pkl", "rb"))

# load dataset
data = pd.read_csv("dataset/dataset.csv").fillna("")
X = data.drop("Disease", axis=1)
y = data["Disease"]

# encode same way as training
X_encoded = pd.get_dummies(X, prefix_sep="=")
X_encoded.columns = [c.replace('= ', '=').replace(' =', '=') for c in X_encoded.columns]

# align columns
for col in feature_cols:
    if col not in X_encoded.columns:
        X_encoded[col] = 0
X_encoded = X_encoded[feature_cols]

# predictions
preds = model.predict(X_encoded)

print("Training accuracy:", accuracy_score(y, preds))
print(classification_report(y, preds))
