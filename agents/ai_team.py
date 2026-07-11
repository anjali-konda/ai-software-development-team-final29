import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_project(requirement):

    prompt = f"""
You are an AI Software Development Team.

Project:
{requirement}

Return ONLY valid JSON.

{{
  "Requirement": {{
    "Functional Requirements":[
      "...","...","...","...","..."
    ],
    "Non Functional Requirements":[
      "...","...","...","...","..."
    ]
  }},

  "Project": {{
    "Timeline":"12 Weeks",
    "Modules":[
      "...","...","...","...","..."
    ]
  }},

  "Developer": {{
    "Frontend":[
      "...","..."
    ],
    "Backend":[
      "...","..."
    ],
    "Database":[
      "..."
    ]
  }},

  "Tester": {{
    "Test Cases":[
      "...","...","...","...","..."
    ]
  }},

  "Documentation": {{
    "Sections":[
      "Software Requirement Specification (SRS)",
      "System Design Document",
      "Database Design Document",
      "Test Plan",
      "User Manual"
    ]
  }}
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