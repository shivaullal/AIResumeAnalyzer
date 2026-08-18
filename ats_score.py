def calculate_ats_score(
    resume_text,
    skills,
    skill_match_percentage=0
):
    """
    Calculate a simple ATS-style score.

    This is a project-specific scoring system,
    not an official ATS score.
    """

    score = 0

    # ----------------------------
    # Skills - 30 points
    # ----------------------------

    skill_score = min(
        len(skills) * 2,
        30
    )

    score += skill_score

    # ----------------------------
    # Resume content - 20 points
    # ----------------------------

    text = resume_text.lower()

    sections = [
        "education",
        "experience",
        "projects",
        "skills"
    ]

    section_score = 0

    for section in sections:

        if section in text:
            section_score += 5

    score += min(section_score, 20)

    # ----------------------------
    # Contact information - 10
    # ----------------------------

    contact_score = 0

    if "@" in resume_text:
        contact_score += 5

    if any(
        char.isdigit()
        for char in resume_text
    ):
        contact_score += 5

    score += contact_score

    # ----------------------------
    # Job match - 40
    # ----------------------------

    match_score = round(
        skill_match_percentage * 0.4
    )

    score += match_score

    # Maximum 100
    score = min(score, 100)

    return {
        "total": score,
        "skills": skill_score,
        "sections": min(section_score, 20),
        "contact": contact_score,
        "job_match": match_score
    }