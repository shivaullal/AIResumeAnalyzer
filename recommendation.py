def generate_recommendations(
    resume_text,
    skills,
    missing_skills,
    ats_score
):

    recommendations = []

    text = resume_text.lower()

    # Skill recommendation
    if len(skills) < 5:

        recommendations.append(
            "Add more relevant technical skills "
            "that you genuinely have experience with."
        )

    # Projects
    if "projects" not in text:

        recommendations.append(
            "Add a dedicated Projects section "
            "with technologies and measurable results."
        )

    # Experience
    if "experience" not in text and "internship" not in text:

        recommendations.append(
            "Add internship or professional experience "
            "with clear responsibilities and achievements."
        )

    # Missing skills
    if missing_skills:

        skills_text = ", ".join(
            missing_skills[:5]
        )

        recommendations.append(
            f"Relevant job skills not found in your resume: "
            f"{skills_text}. Add them only if you genuinely possess them."
        )

    # Quantifiable achievements
    numbers = [
        char for char in resume_text
        if char.isdigit()
    ]

    if len(numbers) < 5:

        recommendations.append(
            "Use measurable achievements such as "
            "percentages, project size, users, accuracy, "
            "or dataset size where applicable."
        )

    # ATS score
    if ats_score < 60:

        recommendations.append(
            "Improve keyword alignment, technical skills, "
            "projects, and resume structure."
        )

    elif ats_score < 80:

        recommendations.append(
            "Your resume has a good foundation. "
            "Improve job-specific keyword matching."
        )

    else:

        recommendations.append(
            "Strong overall structure. "
            "Tailor the resume for each target job."
        )

    return recommendations