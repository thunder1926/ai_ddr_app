from groq import Groq

client = Groq(api_key="")

def generate_ddr(data):
    prompt = f"""
Generate a clean, structured Detailed Diagnostic Report.

STRICT FORMAT:

## Property Issue Summary
- Bullet points only

## Area-wise Observations
- Area: Living Room
  - Issue:
  - Details:

## Probable Root Cause
- Bullet points

## Severity Assessment
- Explain severity clearly

## Recommended Actions
- Bullet points

## Additional Notes
- Bullet points

## Missing Information
- Use "Not Available" if needed

RULES:
- Do NOT write everything in one paragraph
- Use proper spacing
- Use bullet points
- Keep it clean and readable

Data:
{data}
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content