required_skills = set(input().split())
student_skills = set(input().split())

missing_skills = required_skills - student_skills
extra_skills = student_skills - required_skills

print("Missing skills:", missing_skills)
print("Extra skills:", extra_skills)
