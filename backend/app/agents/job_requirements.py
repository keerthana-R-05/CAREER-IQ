
import re

from app.agents.candidate_profile import SKILL_ALIASES


ROLE_SKILLS = {
    "python developer": [
        "python", "sql", "data structures",
        "flask", "api development"
    ],
    "java developer": [
        "java", "sql", "data structures", "spring", "oop"
    ],
    "frontend developer": [
        "javascript", "html", "css", "react", "responsive design"
    ],
    "data analyst": [
        "sql", "python", "pandas", "excel",
        "data visualisation", "statistics", "power bi"
    ],
    "qa automation engineer": [
        "selenium", "java", "python", "testing", "api testing"
    ],
}


def canonical_role(value: str) -> str:
    value = (value or "").strip().lower()

    aliases = {
        "qa engineer": "qa automation engineer",
        "automation tester": "qa automation engineer",
        "web developer": "frontend developer",
        "data analytics": "data analyst",
    }

    for alias, canonical in aliases.items():
        if alias in value:
            return canonical.title()

    for key in ROLE_SKILLS:
        if key in value:
            return key.title()

    return (value or "Unknown role").strip()


def detect_jd_role(job_description: str) -> str:
    jd = (job_description or "").lower()

    if not jd.strip():
        return ""

    title_patterns = [
        ("qa automation engineer", [
            "qa automation engineer",
            "automation test engineer",
            "qa engineer",
        ]),
        ("frontend developer", [
            "frontend developer",
            "front-end developer",
            "react developer",
        ]),
        ("data analyst", [
            "data analyst",
            "business data analyst",
        ]),
        ("java developer", [
            "java developer",
            "java software engineer",
        ]),
        ("python developer", [
            "python developer",
            "python software engineer",
        ]),
    ]

    for role, phrases in title_patterns:
        if any(phrase in jd for phrase in phrases):
            return role.title()

    return ""


def extract_jd_skills(job_description: str):
    jd = (job_description or "").lower()

    required = []
    preferred = []

    preferred_markers = [
        "preferred",
        "nice to have",
        "good to have",
        "bonus",
        "optional",
        "desirable"
    ]

    lines = jd.splitlines()

    for canonical, aliases in SKILL_ALIASES.items():

        found_required = False
        found_preferred = False

        for line in lines:
            line_lower = line.lower()

            matched = any(
                re.search(
                    r"(?<![a-z0-9])" + re.escape(alias.lower())
                    + r"(?![a-z0-9])",
                    line_lower
                )
                for alias in aliases
            )

            if not matched:
                continue

            if any(marker in line_lower for marker in preferred_markers):
                found_preferred = True
            else:
                found_required = True

        if found_required:
            required.append(canonical)
        elif found_preferred:
            preferred.append(canonical)

    return required, preferred


def analyse_job(
    target_role: str,
    job_description: str = "",
    resume_skills=None
) -> dict:

    target = canonical_role(target_role)

    role_key = next(
        (key for key in ROLE_SKILLS if key in target.lower()),
        ""
    )

    jd_role = detect_jd_role(job_description)

    has_jd = bool((job_description or "").strip())

    if has_jd:
        jd_required, jd_preferred = extract_jd_skills(job_description)

        if jd_required or jd_preferred:
            required = jd_required
            preferred = jd_preferred
            source = "job_description"
        else:
            required = ROLE_SKILLS.get(role_key, [])
            preferred = []
            source = "default_role_catalogue"
    else:
        required = ROLE_SKILLS.get(role_key, [])
        preferred = []
        source = "default_role_catalogue"

    resume = {
        str(skill).lower().strip()
        for skill in (resume_skills or [])
    }

    matched = [
        skill for skill in required
        if skill.lower() in resume
    ]

    gaps = [
        skill for skill in required
        if skill.lower() not in resume
    ]

    additional = [
        skill for skill in resume
        if skill not in required and skill not in preferred
    ]

    match_percentage = (
        round((len(matched) / len(required)) * 100)
        if required else None
    )

    jd_mismatch = bool(
        target_role and jd_role
        and jd_role.lower() != target.lower()
    )

    resume_mismatch = bool(
        target_role and resume and not matched
    )

    message = (
        "Skills were extracted from the supplied job description."
        if source == "job_description"
        else "Expected skills were taken from the default role catalogue."
    )

    return {
        "target_role": target,
        "detected_role": jd_role or target,
        "jd_detected_role": jd_role,
        "skill_source": source,
        "required_skills": required,
        "preferred_skills": preferred,
        "resume_matched_skills": matched,
        "resume_skill_gaps": gaps,
        "additional_resume_skills": sorted(additional),
        "match_percentage": match_percentage,
        "jd_target_mismatch": jd_mismatch,
        "resume_target_mismatch": resume_mismatch,
        "message": message,
    }
