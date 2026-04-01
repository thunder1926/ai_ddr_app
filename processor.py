import json
import re
from groq import Groq

client = Groq(api_key="g")

def structure_data(text):
    prompt = f"""
    Extract structured observations.

    ONLY return JSON:
    [
      {{
        "area": "",
        "issue": "",
        "details": "",
        "severity": "Low/Medium/High",
        "confidence": 0-100
      }}
    ]

    Text:
    {text[:2000]}
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    content = response.choices[0].message.content

    match = re.search(r"\[.*\]", content, re.DOTALL)
    if match:
        try:
            return json.loads(match.group(0))
        except:
            pass

    return []

def merge_data(d1, d2):
    merged = {}
    for item in d1 + d2:
        area = item.get("area", "General")
        merged.setdefault(area, []).append(item)
    return merged