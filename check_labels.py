import pandas as pd
file_path = "dataset/PhiUSIIL_Phishing_URL_Dataset.csv"
df = pd.read_csv(file_path,usecols=["label"])
print("Dataset loaded successfully!")
print("\nLabel counts:")
print(df["label"].value_counts())