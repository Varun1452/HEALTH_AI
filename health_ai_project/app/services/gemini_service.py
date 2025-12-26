import os
import json
import google.generativeai as genai
from dotenv import load_dotenv
from fastapi import HTTPException
from google.api_core.exceptions import ResourceExhausted

load_dotenv()

# 🔐 Configure Gemini
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

# ✅ VERIFIED WORKING MODEL
model = genai.GenerativeModel("models/gemini-flash-latest")


def _build_prompt(data, mode: str):
    """
    mode:
    - user_baseline
    - normal_comparison
    """

    if mode == "user_baseline":
        comparison_text = """
You are comparing the user's last 7 days
with the user's own previous 13-day baseline.
"""
    else:  # normal_comparison
        comparison_text = """
You are comparing the user's last 7 days
with a general healthy adult lifestyle pattern.
Do NOT assume disease or illness.
"""

    return f"""
You are a health insight assistant.

Rules:
- Do NOT diagnose diseases
- Do NOT mention medical conditions
- Use simple, non-medical language
- Base insights only on trends
- Give exactly ONE suggestion

{comparison_text}

User health data (JSON):
{json.dumps(data, indent=2)}

Return STRICT JSON ONLY in this format:

{{
  "current_state": "<short phrase>",
  "key_observations": [
    "<observation 1>",
    "<observation 2>",
    "<observation 3>"
  ],
  "ai_explanation": "<short paragraph>",
  "one_suggestion": "<single simple suggestion>"
}}
"""


def analyze_health_with_gemini(last_20_days_data, mode="user_baseline"):
    prompt = _build_prompt(last_20_days_data, mode)

    try:
        response = model.generate_content(prompt)
        raw_text = response.text.strip()

        # 🧹 Clean ```json wrappers if Gemini adds them
        if raw_text.startswith("```"):
            raw_text = raw_text.replace("```json", "").replace("```", "").strip()

        return json.loads(raw_text)

    except ResourceExhausted:
        # 🚫 Gemini quota exceeded
        raise HTTPException(
            status_code=429,
            detail="AI usage limit reached. Please try again later."
        )

    except json.JSONDecodeError:
        # ⚠️ AI returned invalid JSON
        return {
            "current_state": "Analysis unavailable",
            "key_observations": [],
            "ai_explanation": "AI response could not be parsed at this time.",
            "one_suggestion": "Please try again later."
        }

    except Exception as e:
        # ❌ Any unexpected Gemini failure
        raise HTTPException(
            status_code=500,
            detail=f"AI analysis failed: {str(e)}"
        )
