"""Gemini API helpers. Gracefully falls back to offline mock content
if GEMINI_API_KEY is not configured."""
import os, json
try:
    from dotenv import load_dotenv; load_dotenv()
    print("GEMINI_API_KEY =", os.getenv("GEMINI_API_KEY"))
except Exception: pass

API_KEY = os.getenv("GEMINI_API_KEY","").strip()
_MODEL = None

def _model():
    global _MODEL
    if _MODEL is not None or not API_KEY: return _MODEL
    import google.generativeai as genai
    genai.configure(api_key=API_KEY)
    _MODEL = genai.GenerativeModel("gemini-flash-latest")
    return _MODEL

def is_configured(): return bool(API_KEY)

def generate(prompt:str, system:str="You are FutureAble AI, an empathetic career mentor for differently-abled students.") -> str:
    m = _model()
    if m is None:
        return _mock(prompt)
    try:
        resp = m.generate_content(
    f"{system}\n\n{prompt}"
)
        return resp.text or _mock(prompt)
    except Exception as e:
        return f"⚠️ Gemini error: {e}\n\n" + _mock(prompt)

def chat_reply(history, user_msg):
    m = _model()
    if m is None: return _mock(user_msg)
    try:
        convo = m.start_chat(history=[{"role":h["role"],"parts":[h["content"]]} for h in history])
        r = convo.send_message(user_msg)
        return r.text
    except Exception as e:
        return f"⚠️ Gemini error: {e}\n\n" + _mock(user_msg)

# ---------- Domain helpers ----------
def career_recommendations(profile:dict)->str:
    p = f"""Student profile:
- Age: {profile.get('age')}
- Disability: {profile.get('disability')}
- Education stage: {profile.get('education_stage')}
- State: {profile.get('state')}
- Interests: {profile.get('interests')}
- Strengths: {profile.get('strengths')}
- Goal: {profile.get('goal')}

Recommend 5 inclusive, realistic careers. For each give:
1) Career name  2) Why it fits this student  3) Suitable courses & certifications
4) Internship/early opportunities  5) Future growth + India salary range  6) Accessibility tips.
Use clear headings and bullet points."""
    return generate(p)

def skill_gap(current, target):
    return generate(f"Current skills: {current}\nTarget career: {target}\nIdentify missing skills (with severity), required certifications, top free/paid courses, and a 12-week learning plan. Use markdown.")

def roadmap(career, profile):
    return generate(f"Build a year-by-year career roadmap for becoming a {career}. Profile: {json.dumps(profile, default=str)}. Include milestones, skills, projects, certifications, internships, expected salary, future demand. Format as a timeline with clear headers per year/stage.")

def resume(data:dict):
    return generate(f"Write a clean ATS-friendly professional resume in Markdown using this data: {json.dumps(data, default=str)}. Include summary, skills, experience, education, projects, achievements.")

def interview_questions(career):
    return generate(f"Generate 8 mock interview questions for a {career} role plus a model 4-sentence answer for each. Include 3 behavioural and 5 technical/role-specific. Then add a scoring rubric.")

def wellness_tip(context=""):
    return generate(f"Share a short empathetic mental-wellness tip for a differently-abled student. Context: {context}. 4-6 sentences, warm, practical.")

def scheme_match_reason(scheme, profile):
    return generate(f"In 2 sentences, explain why this scheme fits the student.\nScheme: {scheme}\nStudent: {json.dumps(profile, default=str)}")

def parent_guidance(child_profile):
    return generate(f"You are advising a parent of a differently-abled child. Profile: {json.dumps(child_profile, default=str)}. Give: weekly activity plan, recommended therapists/specialists, government schemes to apply for, and emotional-support tips.")

# ---------- Offline fallback ----------
def _mock(prompt):
    return ("**(Offline demo response — set GEMINI_API_KEY to enable live AI)**\n\n"
            "Here is a sample structured answer based on your input:\n\n"
            "- Insight 1: focus on strengths and interests\n"
            "- Insight 2: shortlist 3 inclusive career paths\n"
            "- Insight 3: build skills in 12-week sprints\n"
            "- Insight 4: apply to matching scholarships every quarter\n"
            "- Insight 5: track progress monthly with a mentor\n\n"
            f"_Prompt received_: {prompt[:240]}…")
