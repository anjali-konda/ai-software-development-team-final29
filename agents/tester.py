import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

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

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    text = response.choices[0].message.content.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)