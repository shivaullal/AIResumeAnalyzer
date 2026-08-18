from flask import Flask, render_template, request
from werkzeug.utils import secure_filename

import os
import re

from resume_parser import extract_text_from_pdf
from skill_matcher import extract_skills




app = Flask(__name__)

UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

os.makedirs(UPLOAD_FOLDER, exist_ok=True)




ALLOWED_EXTENSIONS = {"pdf"}


def allowed_file(filename):

    return (
        "." in filename
        and filename.rsplit(".", 1)[1].lower()
        in ALLOWED_EXTENSIONS
    )



def extract_email(text):

    pattern = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return "Not detected"



def extract_phone(text):

    pattern = r"(?:\+91[\s-]?)?[6-9]\d{9}"

    match = re.search(pattern, text)

    if match:
        return match.group(0)

    return "Not detected"



def extract_name(text):

    lines = text.splitlines()

    for line in lines[:20]:

        line = line.strip()

        if not line:
            continue

        
        ignored_words = [
            "resume",
            "curriculum vitae",
            "about me",
            "profile",
            "education",
            "skills",
            "technical skills",
            "projects",
            "contact"
        ]

        if line.lower() in ignored_words:
            continue

        
        if "@" in line:
            continue

        if re.search(r"\d{7,}", line):
            continue


        if "http" in line.lower():
            continue

        
        words = line.split()

        if 2 <= len(words) <= 4:

            
            if all(re.search(r"[A-Za-z]", word) for word in words):

                return line

    return "Not detected"




def calculate_skill_match(skills):

    if not skills:
        return 0



    target_skills = 10

    score = min((len(skills) / target_skills) * 100, 100)

    return round(score, 1)



def calculate_similarity(resume_text):

    if not resume_text:
        return 0

   
    important_keywords = [

        "python",
        "java",
        "javascript",
        "django",
        "flask",
        "sql",
        "postgresql",
        "docker",
        "aws",
        "machine learning",
        "data science",
        "rest api",
        "react",
        "git",
        "github",
        "html",
        "css"

    ]

    text = resume_text.lower()

    found = 0

    for keyword in important_keywords:

        if keyword in text:
            found += 1

    similarity = (
        found / len(important_keywords)
    ) * 100

    return round(similarity, 1)



def calculate_ats_score(
    resume_text,
    skills,
    email,
    phone
):

    score = 0



    if skills:

        skill_score = min(len(skills) * 3, 30)

        score += skill_score


    if email != "Not detected":

        score += 10


    if phone != "Not detected":

        score += 10



    text = resume_text.lower()

    sections = [

        "education",
        "experience",
        "projects",
        "skills",
        "certifications"

    ]

    section_count = 0

    for section in sections:

        if section in text:

            section_count += 1


    score += section_count * 5


    if len(resume_text) > 1000:

        score += 10

    elif len(resume_text) > 500:

        score += 5



    score = min(score, 100)

    return score


def generate_recommendations(
    resume_text,
    skills,
    ats_score
):

    recommendations = []

    text = resume_text.lower()



    if ats_score < 60:

        recommendations.append(
            "Improve your ATS score by adding relevant technical skills, projects and measurable achievements."
        )

    elif ats_score < 80:

        recommendations.append(
            "Your ATS score is moderate. Add more job-specific keywords and quantify your project achievements."
        )

    else:

        recommendations.append(
            "Your resume has a strong ATS score. Continue tailoring keywords for each job description."
        )



    if len(skills) < 5:

        recommendations.append(
            "Add more relevant technical skills that match the job you are applying for."
        )


 

    if "project" not in text:

        recommendations.append(
            "Add relevant projects with technologies used and measurable results."
        )


   


    if "experience" not in text and "internship" not in text:

        recommendations.append(
            "Add internship, work experience or practical development experience."
        )



    achievement_words = [

        "increased",
        "improved",
        "reduced",
        "developed",
        "implemented",
        "achieved",
        "trained",
        "built"

    ]

    has_achievement = any(
        word in text
        for word in achievement_words
    )


    if not has_achievement:

        recommendations.append(
            "Use action verbs and measurable results such as percentages, number of users, datasets or performance improvements."
        )


    

    recommendations.append(
        "Customize your resume for every job by matching important keywords from the job description."
    )


    return recommendations



@app.route("/")
def home():

    return render_template("index.html")



@app.route("/analyze", methods=["POST"])
def analyze():


    if "resume" not in request.files:

        return "No resume file uploaded."


    resume = request.files["resume"]


    if resume.filename == "":

        return "Please select a resume."


  

    if not allowed_file(resume.filename):

        return "Only PDF files are allowed."


  
    filename = secure_filename(
        resume.filename
    )


    file_path = os.path.join(
        app.config["UPLOAD_FOLDER"],
        filename
    )



    resume.save(file_path)


    try:

     

        resume_text = extract_text_from_pdf(
            file_path
        )



        name = extract_name(
            resume_text
        )

        email = extract_email(
            resume_text
        )

        phone = extract_phone(
            resume_text
        )



        skills = extract_skills(
            resume_text
        )


      

        skill_match = calculate_skill_match(
            skills
        )




        similarity = calculate_similarity(
            resume_text
        )



        ats_score = calculate_ats_score(
            resume_text,
            skills,
            email,
            phone
        )


      

        job_skills = [

            "python",
            "django",
            "flask",
            "sql",
            "postgresql",
            "docker",
            "aws",
            "rest api",
            "git",
            "javascript"

        ]


        resume_skills_lower = [

            skill.lower()
            for skill in skills

        ]


        matched_skills = []

        missing_skills = []


        for skill in job_skills:

            if skill in resume_skills_lower:

                matched_skills.append(
                    skill.title()
                )

            else:

                missing_skills.append(
                    skill.title()
                )


    

        recommendations = generate_recommendations(

            resume_text,

            skills,

            ats_score

        )


        return render_template(

            "result.html",

            ats_score=ats_score,

            skill_match=skill_match,

            similarity=similarity,

            name=name,

            email=email,

            phone=phone,

            skills=skills,

            matched_skills=matched_skills,

            missing_skills=missing_skills,

            recommendations=recommendations,

            resume_text=resume_text

        )


    except Exception as e:

        return f"""
        <h1>Error analyzing resume</h1>

        <p>{str(e)}</p>

        <p>
        Check your terminal for more details.
        </p>
        """




if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=True
    )