from flask import Flask, render_template, request
import joblib
import re
from PIL import Image
import nltk
from nltk.corpus import stopwords
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

nltk.download('stopwords')

app = Flask(__name__)

model = joblib.load("model/scam_model.pkl")
tfidf = joblib.load("model/tfidf.pkl")

stop_words = set(stopwords.words("english"))

suspicious_keywords = [
    "urgent", "immediate", "limited slots", "work from home",
    "no interview", "quick hiring", "easy money"
]

def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-zA-Z]", " ", text)
    words = text.split()
    words = [w for w in words if w not in stop_words]
    return " ".join(words)

@app.route("/")
def home():
    return render_template("index.html")
@app.route("/predict", methods=["POST"])
def predict():

    extracted_text = ""

    # IMAGE INPUT
    if "job_image" in request.files and request.files["job_image"].filename != "":
        image = Image.open(request.files["job_image"])
        extracted_text = pytesseract.image_to_string(image)

    # TEXT INPUT
    else:
        extracted_text = request.form["description"]

    # ✅ NEW: Validate OCR / text input
    if extracted_text.strip() == "":
        return render_template(
            "result.html",
            result="⚠️ Unable to extract text from image",
            probability="N/A"
        )
    print("OCR EXTRACTED TEXT:\n", extracted_text)

    cleaned = clean_text(extracted_text)
    vector = tfidf.transform([cleaned])

    probability = model.predict_proba(vector)[0][1]

    keyword_count = sum(
        1 for word in suspicious_keywords if word in extracted_text.lower()
    )

    if probability > 0.7:
        result = "❌ Scam Job"
    elif keyword_count >= 2:
        result = "⚠️ Possibly Scam"
    else:
        result = "✅ Legit Job"

    return render_template(
        "result.html",
        result=result,
        probability=round(probability * 100, 2)
    )



if __name__ == "__main__":
    app.run(debug=True)
