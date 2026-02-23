import os
import json
from groq import Groq

class GrammarEvaluator:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def evaluate(self, text: str):
        prompt = f"""
        Check the grammar and professional tone of the following interview transcript.
        Transcript: "{text}"
        Return STRICT JSON ONLY:
        {{
            "grammar_score": 0-10,
            "grammar_error_count": number,
            "professional_tone_score": 0-10
        }}
        """
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)