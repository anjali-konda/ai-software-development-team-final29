import os
import json
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def test(requirement):

    prompt = f"""
You are a Software QA Tester.

Project:
{requirement}

Generate ONLY 5 short software test case names.

Rules:
- Return ONLY valid JSON.
- Do NOT include id.
- Do NOT include steps.
- Do NOT include expected_result.
- Each test case maximum 5 words.

Example:

{{
    "Test Cases":[
        "User Login Test",
        "Registration Test",
        "Payment Test",
        "Search Function Test",
        "Logout Test"
    ]
}}
"""

    response = model.generate_content(prompt)

    text = response.text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)