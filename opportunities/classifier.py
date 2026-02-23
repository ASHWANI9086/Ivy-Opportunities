# opportunities/classifier.py
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
import pickle

# Training dataset
training_data = [
    ("Deep Learning Workshop at MIT", "AI"),
    ("International Law Seminar", "Law"),
    ("Biomedical Research Internship", "Biomedical"),
    ("Electrical Engineering Hackathon", "Engineering")
]
texts, labels = zip(*training_data)

vectorizer = TfidfVectorizer()
X = vectorizer.fit_transform(texts)
model = MultinomialNB()
model.fit(X, labels)

# Save model
with open("opportunity_model.pkl", "wb") as f:
    pickle.dump((vectorizer, model), f)

# Classification
def classify_opportunity(text):
    with open("opportunity_model.pkl", "rb") as f:
        vectorizer, model = pickle.load(f)
    X_test = vectorizer.transform([text])
    return model.predict(X_test)[0]