
from fastapi import APIRouter
from urllib.parse import urlencode

<<<<<<< HEAD

def build_job_portals(role, location, experience_terms, skills_list):
    """Build six distinct external searches using the selected filters."""
    role = (role or "Data Analyst").strip()
    location = (location or "").strip()
    skills = [str(skill).strip() for skill in (skills_list or []) if str(skill).strip()]
    keywords = " ".join([role, experience_terms, *skills[:5]]).strip()
    slug = "-".join(role.lower().split())
    location_slug = "-".join(location.lower().split())

    portals = [
        {
            "name": "LinkedIn Jobs",
            "url": "https://www.linkedin.com/jobs/search/?" + urlencode({
                "keywords": keywords,
                **({"location": location} if location else {}),
            }),
        },
        {
            "name": "Naukri",
            "url": "https://www.naukri.com/" + slug + "-jobs" + ("-in-" + location_slug if location_slug else ""),
        },
        {
            "name": "Indeed",
            "url": "https://in.indeed.com/jobs?" + urlencode({
                "q": keywords,
                **({"l": location} if location else {}),
            }),
        },
        {
            "name": "Foundit",
            "url": "https://www.foundit.in/srp/results?" + urlencode({
                "query": keywords,
                **({"locations": location} if location else {}),
            }),
        },
        {
            "name": "Internshala",
            "url": "https://internshala.com/internships/" + slug + "-internships" + ("/in-" + location_slug if location_slug else ""),
        },
        {
            "name": "Wellfound",
            "url": "https://wellfound.com/role/" + slug + ("?" + urlencode({"location": location, "q": experience_terms}) if location else "?" + urlencode({"q": experience_terms})),
        },
    ]

    for portal in portals:
        place = location if location else "your selected location"
        portal["description"] = (
            f"Search {role} opportunities for {experience_terms} in {place}. "
            "Check each platform for current vacancies and eligibility."
        )
    return portals


=======
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
router = APIRouter(
    prefix="/api/catalog",
    tags=["Jobs and Learning"]
)

ROLE_JOBS = {
    "data analyst": [
        ("Junior Data Analyst", ["SQL", "Python", "Pandas"]),
        ("Business Data Analyst", ["Excel", "SQL", "Data visualisation"]),
        ("Data Analyst Intern", ["Excel", "SQL", "Python"])
    ],

    "associate data scientist": [
        ("Associate Data Scientist", ["Python", "Pandas", "Statistics"]),
        ("Data Science Intern", ["Python", "Machine Learning", "NumPy"]),
        ("Junior Data Scientist", ["Python", "SQL", "Scikit-learn"])
    ],

    "junior machine learning intern": [
        ("Machine Learning Intern", ["Python", "Machine Learning"]),
        ("Junior ML Engineer", ["Python", "Scikit-learn", "NumPy"])
    ],

    "junior python developer": [
        ("Junior Python Developer", ["Python", "Flask", "SQL"]),
        ("Python Backend Developer", ["Python", "REST API", "SQL"]),
        ("Python Developer Intern", ["Python", "Data structures"])
    ],

<<<<<<< HEAD
    "junior java developer": [
        ("Junior Java Developer", ["Java", "OOP", "SQL"]),
        ("Java Backend Developer", ["Java", "Spring Boot", "REST API"]),
        ("Java Developer Intern", ["Java", "Collections", "SQL"])
    ],

=======
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
    "frontend developer": [
        ("Junior Frontend Developer", ["HTML", "CSS", "JavaScript"]),
        ("React Developer", ["React", "JavaScript", "CSS"]),
        ("Frontend Developer Intern", ["HTML", "CSS", "React"])
    ],

    "qa automation engineer": [
        ("QA Automation Engineer", ["Selenium", "Testing", "Java/Python"]),
        ("Junior QA Engineer", ["Manual testing", "API testing"]),
        ("Automation Tester Intern", ["Selenium", "Python"])
    ]
}


def normalise_role(role):
    value = (role or "").strip().lower()

    aliases = {
        "junior data analyst": "data analyst",
<<<<<<< HEAD
        "java developer": "junior java developer",
        "java developer intern": "junior java developer",
        "java backend developer": "junior java developer",
        "associate data scientist": "associate data scientist",
        "junior machine learning intern": "junior machine learning intern",
        "junior ml engineer": "junior machine learning intern",
=======
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
        "data analyst intern": "data analyst",
        "business data analyst": "data analyst",
        "junior python developer": "junior python developer",
        "python developer": "junior python developer",
        "machine learning intern": "junior machine learning intern",
        "junior ml engineer": "junior machine learning intern",
        "junior data scientist": "associate data scientist",
        "data science intern": "associate data scientist"
    }

    if value in aliases:
        return aliases[value]

    return value


@router.get("/jobs")
def jobs(
    role: str = "",
    roles: str = "",
    skills: str = "",
    experience_tier: str = "fresher",
    location: str = ""
):
    selected_roles = []

    if roles.strip():
        selected_roles.extend(
            item.strip() for item in roles.split(",") if item.strip()
        )

    if role.strip():
        selected_roles.append(role.strip())

    if not selected_roles:
        selected_roles = ["Data Analyst"]

    skills_list = [
        item.strip()
        for item in skills.split(",")
        if item.strip()
    ]

    tier = experience_tier.lower().strip()

    if tier not in {"fresher", "1-3"}:
        tier = "fresher"

    experience_terms = (
        "fresher graduate entry level internship trainee"
        if tier == "fresher"
        else "1 to 3 years junior associate"
    )

    items = []
    seen = set()

    for selected_role in selected_roles:

        key = normalise_role(selected_role)

        rows = ROLE_JOBS.get(key, [])

        for title, required in rows:

            item_id = title.lower().replace(" ", "-")

            if item_id in seen:
                continue

            seen.add(item_id)

            matching = [
                required_skill
                for required_skill in required
                if any(
                    required_skill.lower() in candidate.lower()
                    or candidate.lower() in required_skill.lower()
                    for candidate in skills_list
                )
            ]

            search_terms = [
                title,
                experience_terms,
                *skills_list[:6]
            ]

            if location.strip():
                search_terms.append(location.strip())

            query = " ".join(search_terms)

            params = {
                "keywords": query
            }

            if location.strip():
                params["location"] = location.strip()

            search_url = (
                "https://www.linkedin.com/jobs/search/?"
                + urlencode(params)
            )

            items.append({
                "id": item_id,
                "title": title,
                "company": "External job search",
                "location": location or "Select your preferred location",
                "type": (
                    "Fresher / Entry-level search"
                    if tier == "fresher"
                    else "Early-career search"
                ),
                "experience_tier": tier,
                "skills": required,
                "matching_skills": matching,
                "match_count": len(matching),
                "search_url": search_url
            })

    items.sort(
        key=lambda item: item["match_count"],
        reverse=True
    )

<<<<<<< HEAD
    portals = build_job_portals(selected_roles[0], location, experience_terms, skills_list)

=======
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
    return {
        "live": False,
        "experience_tier": tier,
        "location": location,
<<<<<<< HEAD
        "portals": portals,
        "notice": (
            "These are external job-platform searches generated using your role, "
=======
        "notice": (
            "These are LinkedIn searches generated using your role, "
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
            "resume skills, experience level and location. "
            "They are not individually verified vacancies."
        ),
        "items": items
    }


@router.get("/courses")
def courses():
    return {
        "live": False,
        "notice": "Curated public learning links; not a live course catalogue.",
        "items": [
            {
                "title": "Python Tutorial",
                "provider": "Python.org",
                "url": "https://docs.python.org/3/tutorial/"
            },
            {
                "title": "SQLBolt",
                "provider": "SQLBolt",
                "url": "https://sqlbolt.com/"
            },
            {
                "title": "React Learn",
                "provider": "React",
                "url": "https://react.dev/learn"
            },
            {
                "title": "MDN JavaScript Guide",
                "provider": "MDN",
                "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"
            },
            {
                "title": "Pandas Getting Started",
                "provider": "Pandas",
                "url": "https://pandas.pydata.org/docs/getting_started/index.html"
            },
            {
                "title": "Selenium Documentation",
                "provider": "Selenium",
                "url": "https://www.selenium.dev/documentation/"
            }
        ]
    }
