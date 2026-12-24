
import re

SKILL_ALIASES = {
    "python": ["python"],
    "java": ["java"],
    "c++": ["c++"],
    "javascript": ["javascript", "js"],
    "react": ["react", "react.js"],
    "html": ["html"],
    "css": ["css"],
    "sql": ["sql", "structured query language"],
    "mysql": ["mysql"],
    "postgresql": ["postgresql", "postgres"],
    "flask": ["flask"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "selenium": ["selenium"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "machine learning": ["machine learning", "ml"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "deep learning": ["deep learning"],
    "statistics": ["statistics", "statistical analysis"],
    "excel": ["excel", "microsoft excel", "ms excel"],
    "power bi": ["power bi", "powerbi", "microsoft power bi"],
    "tableau": ["tableau"],
    "data visualisation": ["data visualisation", "data visualization"],
    "data analysis": ["data analysis", "data analytics"],
    "data structures": ["data structures", "dsa"],
    "api development": ["api development", "rest api"],
    "api testing": ["api testing"],
    "testing": ["software testing", "testing"],
    "git": ["git"],
    "github": ["github"],
    "communication": ["communication"],
    "oop": ["oops", "object oriented programming", "oop"],
    "power query": ["power query"],
    "dax": ["dax"],
    "matplotlib": ["matplotlib"],
    "seaborn": ["seaborn"],
    "linux": ["linux"],
    "aws": ["aws", "amazon web services"],
    "azure": ["azure", "microsoft azure"],
    "communication": ["communication"],
    "french": ["french"],
    "german": ["german"],
    "spanish": ["spanish"],
    "hindi": ["hindi"],
    "tamil": ["tamil"],
    "english": ["english"]
}


def contains_term(text, term):
    pattern = r"(?<![a-z0-9])" + re.escape(term.lower()) + r"(?![a-z0-9])"
    return re.search(pattern, text.lower()) is not None


def analyse_candidate(text: str) -> dict:
    lower = text.lower()

    found = []

    for canonical, aliases in SKILL_ALIASES.items():
        if any(contains_term(lower, alias) for alias in aliases):
            if canonical not in found:
                found.append(canonical)

    education = [
        line.strip()
        for line in text.splitlines()
        if any(
            word in line.lower()
            for word in ["b.tech", "b.e.", "bachelor", "master", "degree"]
        )
    ]

    projects = [
        line.strip()
        for line in text.splitlines()
        if "project" in line.lower()
    ]

    experience_band = (
        "1-3 years"
        if re.search(r"\b[1-3]\s*years?\b", lower)
        else "College student / Fresher"
    )

    languages = [
        skill for skill in found
        if skill in ["english", "french", "german", "spanish", "hindi", "tamil"]
    ]

    return {
        "skills": found,
        "education_evidence": education[:5],
        "project_evidence": projects[:8],
        "experience_band": experience_band,
        "languages": languages,
        "evidence_note": (
            "Resume matches are unverified claims until supported by "
            "assessment or documented evidence."
        )
    }
