COURSES = {
    "python": {"title":"Python Official Tutorial", "provider":"Python.org", "url":"https://docs.python.org/3/tutorial/"},
    "sql": {"title":"SQLBolt interactive lessons", "provider":"SQLBolt", "url":"https://sqlbolt.com/"},
    "javascript": {"title":"JavaScript Guide", "provider":"MDN", "url":"https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"},
    "react": {"title":"Learn React", "provider":"React documentation", "url":"https://react.dev/learn"},
    "selenium": {"title":"Selenium Documentation", "provider":"Selenium", "url":"https://www.selenium.dev/documentation/"},
    "pandas": {"title":"Pandas Getting Started", "provider":"Pandas", "url":"https://pandas.pydata.org/docs/getting_started/index.html"},
    "data structures": {"title":"Data Structures and Algorithms", "provider":"GeeksforGeeks", "url":"https://www.geeksforgeeks.org/data-structures/"},
    "api development": {"title":"REST API Tutorial", "provider":"RESTful API", "url":"https://restfulapi.net/"},
    "flask": {"title":"Flask Quickstart", "provider":"Pallets Projects", "url":"https://flask.palletsprojects.com/en/stable/quickstart/"},
    "spring": {"title":"Spring Guides", "provider":"Spring", "url":"https://spring.io/guides"},
    "java": {"title":"Java Tutorials", "provider":" dev.java", "url":"https://dev.java/learn/"},
    "html": {"title":"HTML learning area", "provider":"MDN", "url":"https://developer.mozilla.org/en-US/docs/Learn/HTML"},
    "css": {"title":"CSS learning area", "provider":"MDN", "url":"https://developer.mozilla.org/en-US/docs/Learn/CSS"},
    "excel": {"title":"Excel training", "provider":"Microsoft", "url":"https://support.microsoft.com/en-us/excel"},
    "data visualisation": {"title":"Data visualisation with Tableau", "provider":"Tableau", "url":"https://www.tableau.com/learn/training"},
    "testing": {"title":"Software Testing Foundations", "provider":"ISTQB", "url":"https://www.istqb.org/"},
    "api testing": {"title":"Postman API Fundamentals", "provider":"Postman", "url":"https://learning.postman.com/"},
    "oops": {"title":"Object-Oriented Programming concepts", "provider":"Oracle Java Tutorials", "url":"https://docs.oracle.com/javase/tutorial/java/concepts/"},
    "responsive design": {"title":"Responsive Web Design", "provider":"web.dev", "url":"https://web.dev/learn/design/"}
}

ROLE_PROJECTS = {
    "python developer": "Build a Flask or FastAPI REST service with authentication, SQL persistence, input validation and automated tests.",
    "java developer": "Build a Spring Boot REST API with layered services, validation, database persistence and unit tests.",
    "frontend developer": "Build a responsive React application with accessible forms, API integration, loading states and component tests.",
    "data analyst": "Create an end-to-end analysis: clean a dataset, query it with SQL, analyse it in Pandas and present a dashboard.",
    "qa automation engineer": "Create a Selenium + API automation suite with stable locators, explicit waits, test data setup and reporting."
}

def recommend_learning(profile: dict, requirements: dict, assessment: dict | None = None):
    profile_skills = {str(s).strip().lower() for s in profile.get("skills", [])}
    required = requirements.get("required_skills", [])
    resume_gaps = [s for s in required if str(s).lower() not in profile_skills]
    skill_results = (assessment or {}).get("skill_results", [])
    weak_assessed = [x.get("skill") for x in skill_results if x.get("status") == "needs_learning"]
    strong_assessed = [x.get("skill") for x in skill_results if x.get("status") == "strong"]
    # Preserve order and avoid duplicate labels. Resume gaps are evidence gaps, not proof of inability.
    gaps = list(dict.fromkeys(weak_assessed + resume_gaps))
    resources = []
    steps = []
    for index, skill in enumerate(gaps, 1):
        key = str(skill).lower()
        resource_key = next((k for k in COURSES if k in key or key in k), None)
        resource = COURSES.get(resource_key, {"title": f"Learn {skill}", "provider": "Curated search", "url": f"https://www.google.com/search?q={str(skill).replace(' ', '+')}+tutorial"})
        resources.append({"skill": skill, **resource, "type": "Learning resource"})
        steps.append({"order": index, "skill": skill,
                      "priority": "High" if skill in weak_assessed else "Build evidence",
                      "status": "Needs practice based on MCQ result" if skill in weak_assessed else "Not found in resume; confirm or learn",
                      "why": f"{skill} is relevant to the selected target role. " + ("Your assessment indicates this topic needs more practice." if skill in weak_assessed else "Your resume did not contain clear evidence of this skill; it may still be a skill you have."),
                      "action": f"Study the core concepts of {skill}, practise small exercises, and record a project example that demonstrates it.",
                      "resource": resource})
    role = str(requirements.get("target_role", "")).lower()
    project = next((v for k, v in ROLE_PROJECTS.items() if k in role), "Build a small portfolio project that demonstrates the required skills for your target role.")
    steps.append({"order": len(steps)+1, "skill": "Portfolio project", "priority": "Practical application",
                  "status": "Recommended", "why": "A project provides practical evidence beyond a list of resume keywords.",
                  "action": project, "resource": None})
    steps.append({"order": len(steps)+1, "skill": "Reassessment", "priority": "Progress check",
                  "status": "After learning and practice", "why": "A fresh attempt helps compare performance over time.",
                  "action": "Retake a comparable role-specific assessment and review skill-wise changes.", "resource": None})
    return {"target_role": requirements.get("target_role", ""), "skill_gaps": gaps,
            "resume_only_gaps": resume_gaps, "assessment_gaps": weak_assessed,
            "strong_assessed_skills": strong_assessed, "resources": resources, "steps": steps,
            "roadmap": [f"{step['skill']}: {step['action']}" for step in steps],
            "project_recommendation": project,
            "note": "'Not found in resume' means the resume did not provide evidence; it does not prove the candidate lacks that skill."}
