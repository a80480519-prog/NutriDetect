import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

data = pd.read_csv("data.csv")

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(data["symptoms"])
y = data["vitamin"]

model = MultinomialNB()
model.fit(X, y)

pickle.dump(model, open("model.pkl", "wb"))
pickle.dump(vectorizer, open("vector.pkl", "wb"))

print("AI Model Trained Successfully")
