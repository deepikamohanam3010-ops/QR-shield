import joblib
model = joblib.load("url_model_large.pkl")
url = input("Enter a url:")
prediction = model.predict([url])[0]
if prediction == 1:
    print("Prediction: SUSPICIOUS")
else:
    print("Prediction: BENIGN")
print("Note: This is an experimental prediction, not a safety guarantee.")
