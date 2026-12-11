import pandas as pd
import joblib
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
print("Loading dataset...")
df = pd.read_csv("dataset/PhiUSIIL_Phishing_URL_Dataset.csv", usecols=["URL", "label"])
df = df.dropna(subset=["URL", "label"])
df = df.groupby("label",group_keys=False).sample(n=25000,random_state=42)
x = df["URL"]
y = df["label"].astype(int)
print("Dataseet prepared!")
print("Total URL:", len(df))
x_train, x_test, y_train, y_test = train_test_split(x,y,test_size=0.2, random_state=42,stratify=y)
print("Training AI model...")
model=Pipeline([("vectorizer", TfidfVectorizer(analyzer="char",ngram_range=(2,5),max_features=50000,min_df=2)),("classifier",LogisticRegression(max_iter=1000))])
model.fit(x_train, y_train)
print("Training completed!")
predictions = model.predict(x_test)
print("Accuracy:", accuracy_score(y_test,predictions))
joblib.dump(model, "url_model_large.pkl")
print("Model saved as url_model_large.pkl")