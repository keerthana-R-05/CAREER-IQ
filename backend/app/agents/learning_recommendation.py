<<<<<<< HEAD
"""Assessment-led, role-specific learning recommendations for CareerIQ.

Only MCQ topics marked ``needs_learning`` by skill_assessment.score_answers()
produce lessons. Every supported assessment role has its own curated topic map.
"""

TOPIC_RESOURCES = {
    # ------------------------------------------------------------------
    # DATA ANALYST
    # ------------------------------------------------------------------
    "sql joins": {"skill": "SQL", "topic": "JOIN operations", "title": "SQLBolt: SELECT queries with JOINs", "provider": "SQLBolt", "url": "https://sqlbolt.com/lesson/select_queries_with_joins"},
    "where vs having": {"skill": "SQL", "topic": "WHERE vs HAVING", "title": "W3Schools: SQL HAVING", "provider": "W3Schools", "url": "https://www.w3schools.com/sql/sql_having.asp"},
    "mean vs median": {"skill": "Statistics", "topic": "Mean vs median", "title": "Khan Academy: Mean, median and mode", "provider": "Khan Academy", "url": "https://www.khanacademy.org/math/statistics-probability/summarizing-quantitative-data"},
    "correlation vs causation": {"skill": "Statistics", "topic": "Correlation vs causation", "title": "Khan Academy: Study design and causal relationships", "provider": "Khan Academy", "url": "https://www.khanacademy.org/math/statistics-probability/designing-studies"},
    "null handling": {"skill": "SQL and Pandas", "topic": "NULL and missing-value handling", "title": "Pandas: Working with missing data", "provider": "Pandas documentation", "url": "https://pandas.pydata.org/docs/user_guide/missing_data.html"},
    "primary vs foreign key": {"skill": "SQL", "topic": "Primary vs foreign keys", "title": "SQLBolt: Creating tables", "provider": "SQLBolt", "url": "https://sqlbolt.com/lesson/creating_tables"},
    "pivot tables and lookups": {"skill": "Excel", "topic": "Pivot tables and lookup functions", "title": "Microsoft Excel: PivotTables", "provider": "Microsoft Support", "url": "https://support.microsoft.com/en-us/excel"},
    "data cleaning": {"skill": "Data Analysis", "topic": "Data cleaning", "title": "Pandas: Cleaning and preparing data", "provider": "Pandas documentation", "url": "https://pandas.pydata.org/docs/user_guide/missing_data.html"},
    "chart selection": {"skill": "Power BI", "topic": "Choosing the right chart", "title": "Power BI: Visual types", "provider": "Microsoft Learn", "url": "https://learn.microsoft.com/en-us/power-bi/visuals/"},
    "report validation": {"skill": "Power BI", "topic": "Report validation and data accuracy", "title": "Power BI: Guidance and best practices", "provider": "Microsoft Learn", "url": "https://learn.microsoft.com/en-us/power-bi/guidance/"},

    # ------------------------------------------------------------------
    # PYTHON DEVELOPER
    # ------------------------------------------------------------------
    "list vs tuple vs set vs dict": {"skill": "Python data structures", "topic": "Lists, tuples, sets and dictionaries", "title": "Python tutorial: Data structures", "provider": "Python documentation", "url": "https://docs.python.org/3/tutorial/datastructures.html"},
    "is vs ==": {"skill": "Python fundamentals", "topic": "Identity (is) vs equality (==)", "title": "Python language reference: Comparisons", "provider": "Python documentation", "url": "https://docs.python.org/3/reference/expressions.html#value-comparisons"},
    "mutable default arguments": {"skill": "Python functions", "topic": "Mutable default arguments", "title": "Python FAQ: Shared default values", "provider": "Python documentation", "url": "https://docs.python.org/3/faq/programming.html#why-are-default-values-shared-between-objects"},
    "shallow vs deep copy": {"skill": "Python objects", "topic": "Shallow copy vs deep copy", "title": "Python copy module", "provider": "Python documentation", "url": "https://docs.python.org/3/library/copy.html"},
    "*args and **kwargs": {"skill": "Python functions", "topic": "*args and **kwargs", "title": "Python tutorial: Arbitrary argument lists", "provider": "Python documentation", "url": "https://docs.python.org/3/tutorial/controlflow.html#arbitrary-argument-lists"},
    "list comprehensions vs generators": {"skill": "Python iteration", "topic": "List comprehensions vs generators", "title": "Python tutorial: List comprehensions", "provider": "Python documentation", "url": "https://docs.python.org/3/tutorial/datastructures.html#list-comprehensions"},
    "exception handling": {"skill": "Python error handling", "topic": "Exception handling", "title": "Python tutorial: Errors and exceptions", "provider": "Python documentation", "url": "https://docs.python.org/3/tutorial/errors.html"},
    "oop basics": {"skill": "Python OOP", "topic": "Classes, objects and inheritance", "title": "Python tutorial: Classes", "provider": "Python documentation", "url": "https://docs.python.org/3/tutorial/classes.html"},
    "modules, packages and virtual environments": {"skill": "Python project structure", "topic": "Modules, packages and virtual environments", "title": "Python tutorial: Modules and packages", "provider": "Python documentation", "url": "https://docs.python.org/3/tutorial/modules.html"},
    "python and sql": {"skill": "Python database programming", "topic": "Connecting Python with SQL safely", "title": "Python sqlite3: Parameter substitution", "provider": "Python documentation", "url": "https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries"},

    # ------------------------------------------------------------------
    # JAVA DEVELOPER
    # ------------------------------------------------------------------
    "== vs .equals() and hashcode()": {"skill": "Java fundamentals", "topic": "== vs equals() and hashCode()", "title": "Dev.java: Classes and objects", "provider": "Dev.java", "url": "https://dev.java/learn/classes-objects/"},
    "oop pillars": {"skill": "Java OOP", "topic": "Encapsulation, inheritance, polymorphism and abstraction", "title": "Dev.java: Object-oriented programming concepts", "provider": "Dev.java", "url": "https://dev.java/learn/"},
    "primitives vs wrappers": {"skill": "Java types", "topic": "Primitive types, wrapper classes and autoboxing", "title": "Oracle Java tutorial: Numbers and strings", "provider": "Oracle", "url": "https://docs.oracle.com/javase/tutorial/java/data/"},
    "arraylist, linkedlist and hashmap": {"skill": "Java collections", "topic": "ArrayList, LinkedList and HashMap", "title": "Oracle Java tutorial: Collections", "provider": "Oracle", "url": "https://docs.oracle.com/javase/tutorial/collections/"},
    "checked vs unchecked exceptions": {"skill": "Java error handling", "topic": "Checked vs unchecked exceptions", "title": "Oracle Java tutorial: Exceptions", "provider": "Oracle", "url": "https://docs.oracle.com/javase/tutorial/essential/exceptions/"},
    "final, finally and finalize": {"skill": "Java fundamentals", "topic": "final, finally and finalize", "title": "Dev.java: Classes and objects", "provider": "Dev.java", "url": "https://dev.java/learn/classes-objects/"},
    "access modifiers": {"skill": "Java fundamentals", "topic": "Java access modifiers", "title": "Oracle Java tutorial: Controlling access to members", "provider": "Oracle", "url": "https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html"},
    "overloading vs overriding": {"skill": "Java OOP", "topic": "Method overloading vs overriding", "title": "Oracle Java tutorial: Overriding and hiding methods", "provider": "Oracle", "url": "https://docs.oracle.com/javase/tutorial/java/IandI/override.html"},
    "string immutability and stringbuilder": {"skill": "Java strings", "topic": "String immutability and StringBuilder", "title": "Oracle Java tutorial: Strings", "provider": "Oracle", "url": "https://docs.oracle.com/javase/tutorial/java/data/strings.html"},
    "thread vs process": {"skill": "Java concurrency", "topic": "Threads, processes and Runnable", "title": "Oracle Java tutorial: Concurrency", "provider": "Oracle", "url": "https://docs.oracle.com/javase/tutorial/essential/concurrency/"},

    # ------------------------------------------------------------------
    # FRONTEND DEVELOPER
    # ------------------------------------------------------------------
    "css box model": {"skill": "CSS", "topic": "CSS box model", "title": "MDN: Introduction to the CSS box model", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_box_model/Introduction_to_the_CSS_box_model"},
    "flexbox vs grid": {"skill": "CSS layout", "topic": "Flexbox vs CSS Grid", "title": "MDN: Relationship of Flexbox and Grid", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Web/CSS/CSS_flexible_box_layout/Relationship_of_flexbox_to_other_layout_methods"},
    "var, let and const": {"skill": "JavaScript", "topic": "var, let and const", "title": "MDN: Declaring variables", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Grammar_and_types#declarations"},
    "== vs ===": {"skill": "JavaScript", "topic": "Loose equality (==) vs strict equality (===)", "title": "MDN: Equality comparisons", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Equality_comparisons_and_sameness"},
    "event bubbling and delegation": {"skill": "JavaScript events", "topic": "Event bubbling and delegation", "title": "MDN: Event bubbling", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Learn_web_development/Core/Scripting/Event_bubbling"},
    "semantic html and accessibility": {"skill": "HTML and accessibility", "topic": "Semantic HTML and accessibility", "title": "MDN: HTML semantics", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Glossary/Semantics#semantics_in_html"},
    "promises and async/await": {"skill": "JavaScript asynchronous programming", "topic": "Promises and async/await", "title": "MDN: Using promises", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide/Using_promises"},
    "react props vs state": {"skill": "React", "topic": "React props vs state", "title": "React: Passing props to a component", "provider": "React documentation", "url": "https://react.dev/learn/passing-props-to-a-component"},
    "react list keys": {"skill": "React", "topic": "Rendering lists and using keys", "title": "React: Rendering lists", "provider": "React documentation", "url": "https://react.dev/learn/rendering-lists"},
    "http and cors": {"skill": "Web fundamentals", "topic": "HTTP and Cross-Origin Resource Sharing (CORS)", "title": "MDN: CORS", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/CORS"},

    # ------------------------------------------------------------------
    # QA AUTOMATION ENGINEER
    # ------------------------------------------------------------------
    "manual vs automation testing": {"skill": "Software testing", "topic": "Manual vs automation testing", "title": "Selenium: Getting started", "provider": "Selenium documentation", "url": "https://www.selenium.dev/documentation/"},
    "severity vs priority": {"skill": "Defect management", "topic": "Bug severity vs priority", "title": "Atlassian: Bug tracking and issue management", "provider": "Atlassian", "url": "https://www.atlassian.com/agile/project-management/bug-tracking"},
    "bug report essentials": {"skill": "Defect management", "topic": "Writing clear and reproducible bug reports", "title": "Atlassian: Bug tracking", "provider": "Atlassian", "url": "https://www.atlassian.com/agile/project-management/bug-tracking"},
    "test pyramid": {"skill": "Test strategy", "topic": "The test pyramid", "title": "Martin Fowler: Practical Test Pyramid", "provider": "Martin Fowler", "url": "https://martinfowler.com/articles/practical-test-pyramid.html"},
    "smoke, sanity and regression": {"skill": "Test strategy", "topic": "Smoke, sanity and regression testing", "title": "ISTQB: Certified Tester Foundation Level resources", "provider": "ISTQB", "url": "https://www.istqb.org/certifications/certified-tester-foundation-level"},
    "test locators": {"skill": "Selenium automation", "topic": "Finding elements with reliable test locators", "title": "Selenium: Locating elements", "provider": "Selenium documentation", "url": "https://www.selenium.dev/documentation/webdriver/elements/locators/"},
    "wait strategies": {"skill": "Selenium automation", "topic": "Implicit and explicit wait strategies", "title": "Selenium: Waiting strategies", "provider": "Selenium documentation", "url": "https://www.selenium.dev/documentation/webdriver/waits/"},
    "http status codes": {"skill": "API testing", "topic": "HTTP status codes", "title": "MDN: HTTP response status codes", "provider": "MDN Web Docs", "url": "https://developer.mozilla.org/en-US/docs/Web/HTTP/Status"},
    "positive and negative testing": {"skill": "Test design", "topic": "Positive, negative and boundary testing", "title": "ISTQB: Foundation Level resources", "provider": "ISTQB", "url": "https://www.istqb.org/certifications/certified-tester-foundation-level"},
    "version control for qa": {"skill": "Git for QA", "topic": "Git branches, commits and pull requests", "title": "GitHub: About pull requests", "provider": "GitHub Docs", "url": "https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests"},
}


def _normalise(value):
    """Normalise punctuation and whitespace without losing meaningful symbols."""
    value = str(value or "").strip().lower().replace("–", "-").replace("’", "'")
    return " ".join(value.split())


def recommend_learning(profile: dict, requirements: dict, assessment: dict | None = None):
    """Build lessons only from the submitted assessment's weak MCQ topics."""
    assessment = assessment or {}
    skill_results = assessment.get("skill_results", []) or []

    weak_items = [item for item in skill_results if item.get("status") == "needs_learning"]
    strong_items = [item.get("skill") for item in skill_results if item.get("status") == "strong"]

    groups_by_skill = {}
    unmapped = []
    seen_topics = set()

    for item in weak_items:
        assessment_title = str(item.get("skill", "")).strip()
        resource = TOPIC_RESOURCES.get(_normalise(assessment_title))
        if not resource:
            if assessment_title:
                unmapped.append(assessment_title)
            continue

        topic_key = _normalise(resource["topic"])
        if topic_key in seen_topics:
            continue
        seen_topics.add(topic_key)

        skill = resource["skill"]
        groups_by_skill.setdefault(skill, []).append({
            "assessment_topic": assessment_title,
            **resource,
            "reason": "This topic was marked as needing improvement in your submitted technical MCQ assessment.",
        })

    groups = []
    for skill, topics in groups_by_skill.items():
        groups.append({
            "skill": skill,
            "topics": topics,
            "topic_count": len(topics),
            "summary": f"{len(topics)} topic(s) under {skill} were identified as needing improvement in your assessment.",
        })

    # One roadmap entry per skill, rather than repeating each topic in every section.
    steps = []
    for index, group in enumerate(groups, start=1):
        steps.append({
            "order": index,
            "skill": group["skill"],
            "topic": ", ".join(topic["topic"] for topic in group["topics"]),
            "priority": "High",
            "status": "Assessment-identified learning gap",
            "why": group["summary"],
            "action": f"Study and practise the topics listed in your {group['skill']} learning section.",
            "resource": group["topics"][0],
        })

    # Resume evidence gaps remain separate and never create assessment lessons.
    profile_skills = {_normalise(skill) for skill in (profile.get("skills", []) or [])}
    required_skills = requirements.get("required_skills", []) or []
    resume_gaps = [skill for skill in required_skills if _normalise(skill) not in profile_skills]

    return {
        "target_role": requirements.get("target_role", ""),
        "experience_tier": assessment.get("_meta", {}).get("experience_tier"),
        "skill_gaps": [group["skill"] for group in groups],
        "assessment_gaps": [item.get("skill") for item in weak_items],
        "resume_only_gaps": resume_gaps,
        "strong_assessed_skills": strong_items,
        "learning_groups": groups,
        "resources": [topic for group in groups for topic in group["topics"]],
        "steps": steps,
        "roadmap_phases": [
            {"title": "Study", "description": "Open the recommended resources for the weak topics in each skill group."},
            {"title": "Practise", "description": "Complete the examples and exercises for those same weak topics."},
            {"title": "Reassess", "description": "Retake the technical assessment to check whether those topics have improved."},
        ],
        "unmapped_assessment_topics": unmapped,
        "note": "Recommendations are based on incorrect MCQ topics from your submitted assessment. Topics answered correctly are not recommended as weaknesses. Resume evidence gaps are shown separately.",
=======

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
>>>>>>> d961f8deab6ba69203ee9b8ce7c034565ddb74e8
    }
