import pickle, pandas as pd

model = pickle.load(open('model.pkl','rb'))
features = pickle.load(open('features.pkl','rb'))
print('feature count', len(features))
print('first 10 features', features[:10])

for s in [['chest_pain'], ['headache'], ['itching'], ['fever','cough']]:
    vec = pd.DataFrame([{f: (1 if f in s else 0) for f in features}])[features]
    print(s, model.predict(vec)[0])
