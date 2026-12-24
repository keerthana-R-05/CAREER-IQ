
ROLE_REQUIREMENTS = {
    "Data Analyst": {
        "skills": [
            "sql", "excel", "python", "pandas",
            "statistics", "power bi", "data visualisation"
        ],
        "reason": "Your resume contains data analysis, database, programming or visualisation evidence."
    },
    "Associate Data Scientist": {
        "skills": [
            "python", "pandas", "numpy",
            "statistics", "machine learning", "scikit-learn"
        ],
        "reason": "Your resume contains Python, data processing, statistics or machine-learning evidence."
    },
    "Junior Machine Learning Intern": {
        "skills": [
            "python", "numpy", "pandas",
            "machine learning", "scikit-learn", "statistics"
        ],
        "reason": "Your resume contains foundational programming and machine-learning evidence."
    },
    "Junior Python Developer": {
        "skills": [
            "python", "flask", "django",
            "fastapi", "sql", "api development"
        ],
        "reason": "Your resume contains Python programming or backend development evidence."
    },
<<<<<<< HEAD
    "Java Developer": {
        "skills": [
            "java", "oop", "collections", "spring", "sql", "rest api"
        ],
        "reason": "Your resume contains Java programming, object-oriented development or backend skills."
    },
=======
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
    "Frontend Developer": {
        "skills": [
            "javascript", "react", "html", "css"
        ],
        "reason": "Your resume contains frontend and web development evidence."
    },
    "QA Automation Engineer": {
        "skills": [
            "selenium", "testing", "python",
            "java", "api testing"
        ],
        "reason": "Your resume contains software testing or automation evidence."
    }
}


def recommend_roles(
    profile: dict,
    assessment: dict | None = None,
    target_role: str = ""
):
    resume_skills = {
        str(skill).strip().lower()
        for skill in profile.get("skills", [])
    }

    recommendations = []

    # Keep the selected role visible as the candidate's primary goal.
    if target_role:
        selected = next(
            (
                (name, data)
                for name, data in ROLE_REQUIREMENTS.items()
                if name.lower() in target_role.lower()
                or target_role.lower() in name.lower()
            ),
            None
        )

        if selected:
            name, data = selected
            matched = [
                skill for skill in data["skills"]
                if skill in resume_skills
            ]

            recommendations.append({
                "role": name,
                "reason": "Your selected target role. " + data["reason"],
                "match_percentage": round(
                    len(matched) / len(data["skills"]) * 100
                ),
                "matched_skills": matched,
                "is_selected_target": True
            })
        else:
            recommendations.append({
                "role": target_role,
                "reason": "Your manually selected target role.",
                "match_percentage": None,
                "matched_skills": [],
                "is_selected_target": True
            })

    for name, data in ROLE_REQUIREMENTS.items():

        matched = [
            skill for skill in data["skills"]
            if skill in resume_skills
        ]

        if not matched:
            continue

        percentage = round(
            len(matched) / len(data["skills"]) * 100
        )

        if percentage < 20:
            continue

        if any(
            item["role"].lower() == name.lower()
            for item in recommendations
        ):
            continue

        recommendations.append({
            "role": name,
            "reason": data["reason"],
            "match_percentage": percentage,
            "matched_skills": matched,
            "is_selected_target": False
        })

    recommendations.sort(
        key=lambda item: (
            not item["is_selected_target"],
            -(item["match_percentage"] or 0)
        )
    )

    return recommendations or [{
        "role": "Entry-Level IT Trainee",
        "reason": "There is not enough resume evidence for a more specific recommendation.",
        "match_percentage": None,
        "matched_skills": [],
        "is_selected_target": False
    }]
