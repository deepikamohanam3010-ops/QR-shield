import cv2
import joblib

# Load the trained AI model
model = joblib.load("url_model_large.pkl")

# Ask for the QR image filename
image_path = input("Enter QR image filename: ")

# Read the QR image
image = cv2.imread(image_path)

if image is None:
    print("Image not found! Check the filename.")
else:
    detector = cv2.QRCodeDetector()
    url, points, _ = detector.detectAndDecode(image)

    if url:
        print("QR Code detected!")
        print("Extracted URL:", url)

        prediction = model.predict([url])[0]

        if prediction == 0:
            print("AI Prediction: SUSPICIOUS")
        else:
            print("AI Prediction: BENIGN")

        print("Note: Experimental prediction, not a safety guarantee.")

    else:
        print("No QR Code found!")