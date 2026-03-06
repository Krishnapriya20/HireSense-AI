import pdfplumber
import re
from flask import Flask, request, render_template_string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


app = Flask(__name__)


# ----------------------------
# PDF TEXT EXTRACTION
# ----------------------------

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


# ----------------------------
# EMAIL + PHONE
# ----------------------------

def extract_email(text):
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+"
    match = re.search(pattern, text)
    return match.group(0) if match else "Not Found"


def extract_phone(text):
    pattern = r"\+?\d[\d -]{8,12}\d"
    match = re.search(pattern, text)
    return match.group(0) if match else "Not Found"


# ----------------------------
# AI MATCH SCORE (TF-IDF)
# ----------------------------

def calculate_similarity(resume_text, job_description):

    documents = [resume_text, job_description]

    vectorizer = TfidfVectorizer(stop_words="english")
    tfidf_matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])

    return round(float(similarity[0][0]) * 100, 2)


# ----------------------------
# SIMPLE HTML UI
# ----------------------------

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>HireSense AI</title>
</head>
<body>
    <h2>HireSense AI - Resume Matcher</h2>
    <form method="POST" enctype="multipart/form-data">
        <p>Upload Resume (PDF):</p>
        <input type="file" name="resume" required>

        <p>Paste Job Description:</p>
        <textarea name="job_description" rows="10" cols="60" required></textarea>

        <br><br>
        <button type="submit">Analyze</button>
    </form>

    {% if score %}
        <hr>
        <h3>Results:</h3>
        <p><strong>Email:</strong> {{ email }}</p>
        <p><strong>Phone:</strong> {{ phone }}</p>
        <p><strong>Match Score:</strong> {{ score }}%</p>
    {% endif %}
</body>
</html>
"""


# ----------------------------
# ROUTE
# ----------------------------

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        resume_file = request.files["resume"]
        job_description = request.form["job_description"]

        resume_text = extract_text_from_pdf(resume_file)

        email = extract_email(resume_text)
        phone = extract_phone(resume_text)
        score = calculate_similarity(resume_text, job_description)

        return render_template_string(
            HTML_TEMPLATE,
            email=email,
            phone=phone,
            score=score
        )

    return render_template_string(HTML_TEMPLATE)


if __name__ == "__main__":
    app.run(debug=True)
    