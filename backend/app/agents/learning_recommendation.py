
# Specific learning resources mapped to assessment topics.

TOPIC_RESOURCES = {
    "sql joins": {
        "skill": "SQL",
        "topic": "JOIN operations",
        "title": "SQLBolt - SELECT queries with JOINs",
        "provider": "SQLBolt",
        "url": "https://sqlbolt.com/lesson/select_queries_with_joins"
    },

    "where vs having": {
        "skill": "SQL",
        "topic": "WHERE and HAVING clauses",
        "title": "SQLBolt - Filtering and sorting query results",
        "provider": "SQLBolt",
        "url": "https://sqlbolt.com/lesson/filtering_sorting_query_results"
    },

    "mean vs median": {
        "skill": "Statistics",
        "topic": "Mean and median",
        "title": "Mean, median and mode",
        "provider": "Khan Academy",
        "url": "https://www.khanacademy.org/math/statistics-probability"
    },

    "correlation vs causation": {
        "skill": "Statistics",
        "topic": "Correlation and causation",
        "title": "Correlation and causation",
        "provider": "Khan Academy",
        "url": "https://www.khanacademy.org/math/statistics-probability"
    },

    "null handling": {
        "skill": "SQL and Pandas",
        "topic": "Handling missing values",
        "title": "Pandas - Working with missing data",
        "provider": "Pandas",
        "url": "https://pandas.pydata.org/docs/user_guide/missing_data.html"
    },

    "primary vs foreign key": {
        "skill": "SQL",
        "topic": "Primary and foreign keys",
        "title": "SQLBolt - Database schema and constraints",
        "provider": "SQLBolt",
        "url": "https://sqlbolt.com/"
    },

    "pivot tables and lookups": {
        "skill": "Excel",
        "topic": "Pivot tables and lookup functions",
        "title": "Excel training",
        "provider": "Microsoft",
        "url": "https://support.microsoft.com/en-us/excel"
    },

    "data cleaning": {
        "skill": "Data Analysis",
        "topic": "Data cleaning and preprocessing",
        "title": "Pandas - Data cleaning and missing values",
        "provider": "Pandas",
        "url": "https://pandas.pydata.org/docs/user_guide/missing_data.html"
    },

    "chart selection": {
        "skill": "Data Visualisation",
        "topic": "Choosing appropriate charts",
        "title": "Power BI visualisation documentation",
        "provider": "Microsoft",
        "url": "https://learn.microsoft.com/en-us/power-bi/visuals/"
    },

    "report validation": {
        "skill": "Power BI",
        "topic": "Report validation and data accuracy",
        "title": "Power BI documentation",
        "provider": "Microsoft",
        "url": "https://learn.microsoft.com/en-us/power-bi/"
    }
}


SKILL_RESOURCES = {
    "python": {
        "skill": "Python",
        "topic": "Python fundamentals",
        "title": "Python Official Tutorial",
        "provider": "Python.org",
        "url": "https://docs.python.org/3/tutorial/"
    },

    "sql": {
        "skill": "SQL",
        "topic": "SQL fundamentals",
        "title": "SQLBolt interactive SQL lessons",
        "provider": "SQLBolt",
        "url": "https://sqlbolt.com/"
    },

    "pandas": {
        "skill": "Pandas",
        "topic": "Data manipulation with Pandas",
        "title": "Pandas Getting Started",
        "provider": "Pandas",
        "url": "https://pandas.pydata.org/docs/getting_started/index.html"
    },

    "numpy": {
        "skill": "NumPy",
        "topic": "Numerical computing fundamentals",
        "title": "NumPy quickstart",
        "provider": "NumPy",
        "url": "https://numpy.org/doc/stable/user/quickstart.html"
    },

    "machine learning": {
        "skill": "Machine Learning",
        "topic": "Machine-learning fundamentals",
        "title": "Scikit-learn Getting Started",
        "provider": "Scikit-learn",
        "url": "https://scikit-learn.org/stable/getting_started.html"
    },

    "scikit-learn": {
        "skill": "Scikit-learn",
        "topic": "Model training and evaluation",
        "title": "Scikit-learn Model Evaluation",
        "provider": "Scikit-learn",
        "url": "https://scikit-learn.org/stable/modules/model_evaluation.html"
    },

    "excel": {
        "skill": "Excel",
        "topic": "Excel formulas and analysis",
        "title": "Excel training",
        "provider": "Microsoft",
        "url": "https://support.microsoft.com/en-us/excel"
    },

    "power bi": {
        "skill": "Power BI",
        "topic": "Power BI reports and visualisation",
        "title": "Power BI learning",
        "provider": "Microsoft",
        "url": "https://learn.microsoft.com/en-us/power-bi/"
    },

    "statistics": {
        "skill": "Statistics",
        "topic": "Statistical fundamentals",
        "title": "Statistics and probability",
        "provider": "Khan Academy",
        "url": "https://www.khanacademy.org/math/statistics-probability"
    },

    "javascript": {
        "skill": "JavaScript",
        "topic": "JavaScript fundamentals",
        "title": "JavaScript Guide",
        "provider": "MDN",
        "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"
    },

    "react": {
        "skill": "React",
        "topic": "React fundamentals",
        "title": "Learn React",
        "provider": "React",
        "url": "https://react.dev/learn"
    },

    "selenium": {
        "skill": "Selenium",
        "topic": "Browser automation",
        "title": "Selenium Documentation",
        "provider": "Selenium",
        "url": "https://www.selenium.dev/documentation/"
    },

    "java": {
        "skill": "Java",
        "topic": "Java programming fundamentals",
        "title": "Learn Java",
        "provider": "Dev.java",
        "url": "https://dev.java/learn/"
    }
}


def find_topic_resource(question_title):
    title = str(question_title or "").lower()

    for key, resource in TOPIC_RESOURCES.items():
        if key in title:
            return resource

    return None


def find_skill_resource(skill):
    value = str(skill or "").lower()

    for key, resource in SKILL_RESOURCES.items():
        if key in value or value in key:
            return resource

    return None


def recommend_learning(
    profile: dict,
    requirements: dict,
    assessment: dict | None = None
):
    resume_skills = {
        str(skill).strip().lower()
        for skill in profile.get("skills", [])
    }

    required = requirements.get("required_skills", [])

    resume_gaps = [
        skill for skill in required
        if str(skill).strip().lower() not in resume_skills
    ]

    skill_results = (assessment or {}).get("skill_results", [])

    weak_assessed = [
        item for item in skill_results
        if item.get("status") == "needs_learning"
    ]

    strong_assessed = [
        item.get("skill")
        for item in skill_results
        if item.get("status") == "strong"
    ]

    resources = []
    steps = []
    seen = set()

    # First priority: actual weak assessment topics.
    for item in weak_assessed:

        question_title = item.get("skill", "")

        resource = find_topic_resource(question_title)

        if not resource:
            resource = find_skill_resource(question_title)

        if not resource:
            continue

        key = resource["topic"].lower()

        if key in seen:
            continue

        seen.add(key)

        entry = {
            **resource,
            "reason": (
                "Your technical MCQ result indicates that this topic "
                "needs more practice."
            ),
            "priority": "High",
            "source": "Assessment"
        }

        resources.append(entry)

        steps.append({
            "order": len(steps) + 1,
            "skill": resource["skill"],
            "topic": resource["topic"],
            "priority": "High",
            "status": "Needs practice based on MCQ result",
            "why": entry["reason"],
            "action": (
                f"Study {resource['topic']}, practise examples "
                "and review the concept."
            ),
            "resource": resource
        })

    # Second priority: required skills not evidenced in the resume.
    for skill in resume_gaps:

        resource = find_skill_resource(skill)

        if not resource:
            continue

        key = resource["topic"].lower()

        if key in seen:
            continue

        seen.add(key)

        entry = {
            **resource,
            "reason": (
                "This is a required skill that was not clearly found "
                "in your resume."
            ),
            "priority": "Build evidence",
            "source": "Resume comparison"
        }

        resources.append(entry)

        steps.append({
            "order": len(steps) + 1,
            "skill": skill,
            "topic": resource["topic"],
            "priority": "Build evidence",
            "status": "Not found in resume; confirm or learn",
            "why": entry["reason"],
            "action": (
                f"Study {resource['topic']} and add a practical "
                "project example if you have learned this skill."
            ),
            "resource": resource
        })

    role = str(requirements.get("target_role", ""))

    steps.append({
        "order": len(steps) + 1,
        "skill": "Reassessment",
        "topic": "Track your learning progress",
        "priority": "Progress check",
        "status": "After learning and practice",
        "why": (
            "A fresh attempt helps compare performance "
            "after completing the recommended lessons."
        ),
        "action": (
            "Retake a comparable role-specific assessment "
            "and review your skill-wise changes."
        ),
        "resource": None
    })

    return {
        "target_role": role,
        "skill_gaps": list(dict.fromkeys(
            [item.get("skill") for item in weak_assessed]
            + resume_gaps
        )),
        "resume_only_gaps": resume_gaps,
        "assessment_gaps": [
            item.get("skill") for item in weak_assessed
        ],
        "strong_assessed_skills": strong_assessed,
        "resources": resources,
        "steps": steps,
        "roadmap": [
            f"{step['skill']}: {step['action']}"
            for step in steps
        ],
        "note": (
            "Assessment-based topics are prioritised first. "
            "A missing resume skill means missing evidence, "
            "not proof that the candidate lacks the skill."
        )
    }
