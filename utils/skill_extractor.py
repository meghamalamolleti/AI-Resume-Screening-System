import pandas as pd

skills = pd.read_csv("data/skills.csv")

def extract_skills(text):

    skill_list = skills["Skill"].tolist()

    found_skills = []

    for skill in skill_list:

        if skill.lower() in text.lower():

            found_skills.append(skill)

    found_skills = list(set(found_skills))

    return found_skills