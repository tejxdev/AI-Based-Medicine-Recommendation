import pandas as pd
import pickle

# load features and mapping
feature_cols = pickle.load(open("features.pkl", "rb"))
symptom_feature_map = pickle.load(open("symptom_feature_map.pkl", "rb"))

# function to build feature dict

def build_vector(selected):
    feature_dict = {col: 0 for col in feature_cols}
    for symptom in selected:
        if symptom in symptom_feature_map:
            feature_name = symptom_feature_map[symptom]
            feature_dict[feature_name] = 1
    return feature_dict

_data = pd.read_csv("dataset/dataset.csv").fillna("")
acne_row = _data[_data["Disease"] == "Acne"].iloc[0]
selected = [s.strip() for s in acne_row[1:].tolist() if isinstance(s, str) and s.strip()]
print("selected:", selected)
vector = build_vector(selected)
print("vector nonzero entries:")
for k,v in vector.items():
    if v==1:
        print(k)

# compare to training encoded row
X = _data.drop("Disease", axis=1)
X_encoded = pd.get_dummies(X, prefix_sep="=")
X_encoded.columns = [c.replace('= ', '=').replace(' =', '=') for c in X_encoded.columns]
acne_index = _data[_data["Disease"] == "Acne"].index[0]
train_vec = X_encoded.iloc[acne_index]
print("\ntraining row nonzero features:")
for k,v in train_vec.items():
    if v==1:
        print(k)
