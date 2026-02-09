required_skills = {
    "python": 3,
    "sql": 2,
    "ml": 4
}

candidate_skills = {
    "python": 4,
    "sql": 3,
    "java": 2
}

score = 0

for skill, weight in required_skills.items():
    if skill in candidate_skills:
        score += weight * candidate_skills[skill]

print("Match Score:", score)
