import pickle

with open("models/model.pkl","rb") as f:
    model=pickle.load(f)

# vectorizer
with open("models/vectorizer.pkl","rb") as f:
    vectorizer=pickle.load(f)

def predict(text):
    vec=vectorizer.transform([text])
    return model.predict(vec)[0]
    # prob=model.predict_proba(vec)
    # print(model.classes_)
    # print(prob)