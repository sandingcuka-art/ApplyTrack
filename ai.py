import json
import re
from datetime import date

from google import genai


def _extract_json(text):
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    return json.loads(cleaned)


def organise_notes(notes, api_key, model="gemini-3.5-flash-lite"):
    prompt = f"""
Today is {date.today().isoformat()}.
Extract a short summary and action items from the notes below.

Return only valid JSON in this exact shape:
{{
  "summary": "short summary",
  "actions": [
    {{"task": "action text", "owner": "name or null", "due_date": "YYYY-MM-DD or null"}}
  ]
}}

Rules:
- Use null for unknown owner or due date.
- Convert relative dates based on today's date.
- Do not invent owners or dates.
- Keep the task concise.

Notes:
{notes}
"""

    client = genai.Client(api_key=api_key)
    response = client.models.generate_content(model=model, contents=prompt)
    if not getattr(response, "text", None):
        raise ValueError("The AI returned an empty response.")

    data = _extract_json(response.text)
    if not isinstance(data, dict) or not isinstance(data.get("summary"), str):
        raise ValueError("The AI response has an invalid structure.")
    if not isinstance(data.get("actions"), list):
        raise ValueError("The AI response does not contain a valid actions list.")

    normalised = []
    for action in data["actions"]:
        if not isinstance(action, dict) or not isinstance(action.get("task"), str):
            continue
        normalised.append(
            {
                "task": action["task"].strip(),
                "owner": action.get("owner") if isinstance(action.get("owner"), str) else None,
                "due_date": action.get("due_date") if isinstance(action.get("due_date"), str) else None,
            }
        )
    data["actions"] = normalised
    return data
