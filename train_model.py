import pandas as pd
import numpy as np
import nltk
import re
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

nltk.download('stopwords')
from nltk.corpus import stopwords

data = pd.read_csv("dataset/fake_job_postings.csv")

data.fillna("", inplace=True)

data["text"] = data["title"] + " " + data["company_profile"] + " " + data["description"] + " " + data["requirements"]

stop_words = set(stopwords.words("english"))

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z]", " ", text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

data["text"] = data["text"].apply(clean_text)

X = data["text"]
y = data["fraudulent"]

tfidf = TfidfVectorizer(max_features=5000)
X_tfidf = tfidf.fit_transform(X)

X_train, X_test, y_train, y_test = train_test_split(
    X_tfidf,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = LogisticRegression(max_iter=1000)

model.fit(X_train, y_train)

joblib.dump(model, "model/scam_model.pkl")
joblib.dump(tfidf, "model/tfidf.pkl")

print("Model trained and saved successfully")
