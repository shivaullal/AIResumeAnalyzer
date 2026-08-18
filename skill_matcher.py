import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


SKILLS = [
    "Python",
    "Java",
    "C++",
    "C",
    "JavaScript",
    "SQL",
    "HTML",
    "HTML5",
    "CSS",
    "CSS3",
    "React",
    "Node.js",
    "Flask",
    "Django",
    "FastAPI",
    "REST API",
    "RESTful APIs",
    "PostgreSQL",
    "MySQL",
    "MongoDB",
    "Docker",
    "AWS",
    "Azure",
    "GCP",
    "Git",
    "GitHub",
    "Linux",
    "TensorFlow",
    "Keras",
    "PyTorch",
    "OpenCV",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "Machine Learning",
    "Deep Learning",
    "Data Science",
    "Data Analytics",
    "Power BI",
    "Computer Vision",
    "Neural Networks",
    "DSA",
    "OOP",
    "Operating Systems",
    "Computer Networks",
    "DBMS",
    "System Design",
    "Blockchain",
    "Matplotlib",
]


def extract_skills(resume_text):
    """
    Detect skills from resume text.
    """

    text = resume_text.lower()

    found_skills = []

    for skill in SKILLS:

        pattern = r"\b" + re.escape(skill.lower()) + r"\b"

        if re.search(pattern, text):

            # Avoid duplicates
            if skill not in found_skills:
                found_skills.append(skill)

    return found_skills


def match_skills(resume_text, job_description):
    """
    Compare resume skills with job description.
    """

    resume_skills = extract_skills(resume_text)

    job_text = job_description.lower()

    matched_skills = []
    missing_skills = []

    for skill in resume_skills:

        if skill.lower() in job_text:
            matched_skills.append(skill)

    # Find skills required by job
    for skill in SKILLS:

        if skill.lower() in job_text:

            if skill not in matched_skills:
                missing_skills.append(skill)

    # Calculate skill percentage
    total_required = len(
        matched_skills
    ) + len(
        missing_skills
    )

    if total_required > 0:

        skill_match_percentage = round(
            len(matched_skills)
            / total_required
            * 100,
            2
        )

    else:

        skill_match_percentage = 0

    return {
        "matched": matched_skills,
        "missing": missing_skills,
        "percentage": skill_match_percentage
    }


def calculate_similarity(resume_text, job_description):
    """
    Calculate overall resume/job-description similarity
    using TF-IDF and cosine similarity.
    """

    if not job_description.strip():
        return 0

    documents = [
        resume_text,
        job_description
    ]

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    matrix = vectorizer.fit_transform(documents)

    similarity = cosine_similarity(
        matrix[0:1],
        matrix[1:2]
    )[0][0]

    return round(similarity * 100, 2)