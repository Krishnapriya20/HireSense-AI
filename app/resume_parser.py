import pdfplumber
import re


# ----------------------------
# SKILL DATABASE
# ----------------------------

SKILL_DATABASE = [
    "python",
    "java",
    "c++",
    "machine learning",
    "scikit-learn",
    "nltk",
    "firebase",
    "mysql",
    "react",
    "nodejs",
    "pandas",
    "k-means",
    "pca"
]


# ----------------------------
# PDF TEXT EXTRACTION
# ----------------------------

def extract_text_from_pdf(file_path):
    with pdfplumber.open(file_path) as pdf:
        text = ""
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


# ----------------------------
# EMAIL EXTRACTION
# ----------------------------

def extract_email(text):
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]+"
    match = re.search(email_pattern, text)
    return match.group(0) if match else None


# ----------------------------
# PHONE EXTRACTION
# ----------------------------

def extract_phone(text):
    phone_pattern = r"\+?\d[\d -]{8,12}\d"
    match = re.search(phone_pattern, text)
    return match.group(0) if match else None


# ----------------------------
# SKILL EXTRACTION
# ----------------------------

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill in SKILL_DATABASE:
        if skill in text:
            found_skills.append(skill)

    return found_skills


# ----------------------------
# MATCH SCORE CALCULATION
# ----------------------------

def calculate_match(resume_skills, job_text):
    job_text = job_text.lower()
    required_skills = []

    for skill in SKILL_DATABASE:
        if skill in job_text:
            required_skills.append(skill)

    matched = set(resume_skills).intersection(required_skills)

    score = (len(matched) / len(required_skills)) * 100 if required_skills else 0

    return score, matched, required_skills


# ----------------------------
# MAIN EXECUTION
# ----------------------------

if __name__ == "__main__":

    sample_path = "data/sample_resume.pdf"

    extracted_text = extract_text_from_pdf(sample_path)

    email = extract_email(extracted_text)
    phone = extract_phone(extracted_text)
    resume_skills = extract_skills(extracted_text)

    # Example Job Description
    job_description = """
    We are looking for a Python developer with experience in Machine Learning,
    Scikit-learn, Pandas, and MySQL. Knowledge of React is a plus.
    """

    score, matched, required = calculate_match(resume_skills, job_description)

    print("\n===== Resume Analysis =====\n")

    print("Email:", email)
    print("Phone:", phone)

    print("\nResume Skills Found:")
    print(resume_skills)

    print("\nRequired Skills (from JD):")
    print(required)

    print("\nMatched Skills:")
    print(list(matched))

    print("\nMatch Score:", round(score, 2), "%")
    