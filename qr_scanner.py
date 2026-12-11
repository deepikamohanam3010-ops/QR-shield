import cv2
from urllib.parse import urlparse

def scan_qr(image_path):
    image = cv2.imread(image_path)

    if image is None:
        print("Image not found!")
        return None

    detector = cv2.QRCodeDetector()
    data, points, _ = detector.detectAndDecode(image)

    if data:
        print("QR Code detected!")
        print("Extracted URL:", data)
        check_url(data)
    else:
        print("No QR Code found!")
def check_url(url):
    parsed = urlparse(url)
    warnings = []
    if parsed.scheme !="https":
        warnings.append("Not using HTTPS")
    if not parsed.hostname:
        warnings.append("Invalid URL")
    else:
        if "@" in url:
            warnings.append("Contains @ symbol")
        if len(url) > 100:
            warnings.append("Unusually long URL")
        if any(word in url.lower() for word in
                ["login","verify","password","update"]):
            warnings.append("Contains suspicious keywords")
    if warnings:
        print("Result: SUSPICIOUS")
        for warining in warnings:
            print("-", warnings)
    else:
        print("Result: No obvious warning signs")
if __name__ == "__main__":
    scan_qr("test_qr.png.png")