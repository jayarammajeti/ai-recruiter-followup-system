import os
import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def parse_task(user_input: str):
    prompt = f"""
    Extract task details and return ONLY valid JSON.

    Input: {user_input}

    JSON format:
    {{
        "task": "",
        "time": "HH:MM",
        "frequency": "daily/weekly/once"
    }}
    """

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}]
        )

        content = response.choices[0].message.content

        return json.loads(content)

    except Exception as e:
        return {"error": str(e)}