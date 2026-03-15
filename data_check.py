import pandas as pd

data = pd.read_csv('dataset/dataset.csv').fillna('')
cols = [f'Symptom_{i}' for i in range(1, 18)]
mask = data.apply(lambda r: 'headache' in [s.strip() for s in r[cols] if isinstance(s, str)] and 'chills' in [s.strip() for s in r[cols] if isinstance(s, str)], axis=1)
print('rows with headache and chills:', mask.sum())
print(data[mask][['Disease'] + cols].head(10))
