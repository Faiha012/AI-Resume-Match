#import statements
import pdfplumber
import re
import string
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import nltk
from nltk.corpus import stopwords

#download stopwords
nltk.download('stopwords')

#store stopwords in a variable
stop_words = set(stopwords.words('english'))

def extract_text_from_pdf(pdf_file):
    text = " "
    with pdfplumber.open(pdf_file) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + " "
    return text  

def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'\n',' ',text)
    text = text.translate(str.maketrans(' ',' ',string.punctuation))
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return " ".join(words)

def calculate_match(resume_text,jd_text):
    documents = [resume_text,jd_text]
    vectorizer = TfidfVectorizer()
    tfidf_matrix = vectorizer.fit_transform(documents)
    similarity = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])[0][0]
    score = round(similarity * 100, 2)
    resume_words = set(resume_text.split())
    jd_words = set(jd_text.split())
    matched_keywords = list(resume_words.intersection(jd_words))
    missing_keywords = list(jd_words - resume_words)
    return score, matched_keywords[:20], missing_keywords[:20]

def calculate_final_score(similarity_score, matched_skills, total_required_skills):
    """
    Calculate the final resume score using
    text similarity and skill matching.
    """

    if total_required_skills == 0:
        skill_score = 0
    else:
        skill_score = (len(matched_skills) / total_required_skills) * 100

    final_score = (0.3 * similarity_score) + (0.7 * skill_score)

    return round(final_score, 2)

def extract_skills(text):
    """
    Extracts technical skills from the given text.
    """

    skills = [
        "python",
        "java",
        "c++",
        "javascript",
        "html",
        "css",
        "sql",
        "mysql",
        "mongodb",
        "flask",
        "django",
        "react",
        "node",
        "git",
        "github",
        "docker",
        "kubernetes",
        "tensorflow",
        "pytorch",
        "machine learning",
        "deep learning",
        "numpy",
        "pandas",
        "scikit-learn"
    ]

    text = text.lower()

    found_skills = []

    for skill in skills:
        if skill in text:
            found_skills.append(skill)

    return found_skills

