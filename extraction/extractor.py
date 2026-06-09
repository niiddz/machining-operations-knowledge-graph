from config import client, DEPLOYMENT
import time


def extract_knowledge(operation, text):

    # ============================================
    # LIMIT CONTEXT SIZE
    # ============================================

    text = text[:4000]

    prompt = f"""
You are an expert CNC machining knowledge extraction engine.

Operation:
{operation}

Context:
{text}

Extract ONLY information explicitly present in the context.

Return ONLY valid JSON.

{{
  "operation": "{operation}",
  "parameters": {{
      "cutting_speed": [],
      "feed_rate": [],
      "spindle_speed": [],
      "depth_of_cut": [],
      "surface_finish": [],
      "coolant": [],
      "machining_strategy": [],
      "other_parameters": []
  }},
  "tools": [],
  "gd_t": [],
  "tolerances": []
}}

Rules:
- No explanations
- No markdown
- No hallucinated values
- Keep arrays unique
- Include units exactly as found
"""

    # ============================================
    # RETRY FOR RATE LIMITS
    # ============================================

    for attempt in range(3):

        try:

            response = client.chat.completions.create(

                model=DEPLOYMENT,

                messages=[
                    {
                        "role": "system",
                        "content":
                        "You extract machining knowledge and return only valid JSON."
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],

                temperature=0,

                max_tokens=800

            )

            output = response.choices[0].message.content.strip()

            output = (
                output
                .replace("```json", "")
                .replace("```", "")
                .strip()
            )

            return output

        except Exception as e:

            print(f"Extraction attempt {attempt+1} failed:", e)

            # wait if Azure/OpenAI rate limits
            if "429" in str(e):

                wait_time = (attempt + 1) * 10

                print(
                    f"Rate limit hit. Waiting {wait_time} seconds..."
                )

                time.sleep(wait_time)

                continue

            return ""

    return ""