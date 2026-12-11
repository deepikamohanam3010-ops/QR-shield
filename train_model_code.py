
import pandas as pd
import joblib

from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

# Load the dataset
data = pd.read_csv("dataset/urls.csv")

# Check the dataset
print("Dataset loaded successfully!")
print(data.head())

# Prepare input and output
X = data["url"]
y = data["label"]

# Create the machine learning model
model = Pipeline([
    ("vectorizer", TfidfVectorizer(
        analyzer="char",
        ngram_range=(2, 5)
    )),
    ("classifier", LogisticRegression())
])

# Train the model
model.fit(X, y)

# Save the trained model
joblib.dump(model, "url_model.pkl")

print("Model trained successfully!")
print("Model saved as url_model.pkl")
