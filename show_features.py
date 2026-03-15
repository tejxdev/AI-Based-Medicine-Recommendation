import pickle

fc=pickle.load(open('features.pkl','rb'))
print(len(fc), fc[:30])
