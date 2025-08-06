#backend/services/personalization.py

from utils.prompt_templates import content_prompt

def recommend_content(user_id):
    #Mock profile
    profile = {"level" : "beginner", "intrests" :["AI", "Python"]}
    prompt = content_prompt.format(profile=profile)
    return {"user_id" : user_id, "recommended" : ["Intro to AI", "Python Basics"]}