from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

training_data = [
    ("How to build a chatbot", "AI"),
    ("How to create a website", "Web Development"),
    ("How to train a machine learning model", "Machine Learning"),
    ("How to secure my network", "Cyber Security"),
    ("How to improve SQL queries", "Database"),
    ("How to create mobile applications", "Mobile Development"),
    ("How to learn deep learning", "AI"),
    ("How to deploy app on vercel", "Deployment"),
    ("How to optimize python code", "Programming"),
    ("How to become data scientist", "Data Science"),
]

def train_model():
    texts = [x[0] for x in training_data]
    labels = [x[1] for x in training_data]

    vectorizer = TfidfVectorizer()
    X = vectorizer.fit_transform(texts)

    model = LogisticRegression()
    model.fit(X, labels)

    return model, vectorizer

def predict_category(question, model, vectorizer):
    X = vectorizer.transform([question])
    prediction = model.predict(X)
    return prediction[0]