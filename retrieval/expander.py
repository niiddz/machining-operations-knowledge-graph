from config import client, DEPLOYMENT
import json

def expand_keywords(operation):
    prompt = f"""
Expand the machining operation into useful search keywords.

Input: {operation}

Return JSON:
{{
  "operation": "{operation}",
  "related_terms": []
}}

Include:
- machining parameters
- tools
- formulas
- related terminology

Return only valid JSON.
"""

    response = client.chat.completions.create(
        model=DEPLOYMENT,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3
    )

    try:
        return json.loads(response.choices[0].message.content)
    except:
        return {
            "operation": operation,
            "related_terms": []
        }