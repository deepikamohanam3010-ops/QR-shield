import os
import cv2
import joblib
from urllib.parse import urlparse
from flask import Flask, render_template, request
from werkzeug.utils import secure_filename
from uuid import uuid4

app = Flask(__name__)

app.config["UPLOAD_FOLDER"] = "static/uploads"
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024

os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

# Load the trained AI model
model = joblib.load("url_model_large.pkl")


def scan_qr(image_path):
    image = cv2.imread(image_path)

    if image is None:
        return None

    detector = cv2.QRCodeDetector()
    url, points, _ = detector.detectAndDecode(image)

    return url if url else None


def predict_url(url):
    prediction = model.predict([url])[0]

    if prediction == 0:
        return "Suspicious"
    else:
        return "Legitimate"


def check_url_warnings(url):
    warnings = []
    parsed = urlparse(url)

    if parsed.scheme.lower() != "https":
        warnings.append("URL does not use HTTPS.")

    if not parsed.hostname:
        warnings.append("URL has no valid hostname.")

    if "@" in url:
        warnings.append("URL contains an @ symbol.")

    if len(url) > 100:
        warnings.append("URL is unusually long.")

    keywords = ["login", "verify", "password", "update"]

    if any(word in url.lower() for word in keywords):
        warnings.append("URL contains suspicious keywords.")

    return warnings


@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    extracted_url = None
    error = None
    warnings = []

    if request.method == "POST":

        if "qr_image" not in request.files:
            error = "Please select a QR image."

        else:
            file = request.files["qr_image"]

            if file.filename == "":
                error = "Please select an image."

            else:
                filename = secure_filename(file.filename)

                if not filename:
                    error = "Invalid filename."

                elif not filename.lower().endswith(
                    (".png", ".jpg", ".jpeg")
                ):
                    error = "Only PNG and JPG images are allowed."

                else:
                    unique_name = str(uuid4()) + "_" + filename

                    image_path = os.path.join(
                        app.config["UPLOAD_FOLDER"],
                        unique_name
                    )

                    try:
                        file.save(image_path)

                        extracted_url = scan_qr(image_path)

                        if extracted_url:
                            result = predict_url(extracted_url)
                            warnings = check_url_warnings(extracted_url)

                        else:
                            error = "No QR code detected in this image."

                    except Exception:
                        error = "Unable to process this image."

                    finally:
                        if os.path.exists(image_path):
                            os.remove(image_path)

    return render_template(
        "index.html",
        result=result,
        url=extracted_url,
        error=error,
        warnings=warnings
    )


if __name__ == "__main__":
    app.run(debug=True)