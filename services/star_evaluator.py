import os
import json
from groq import Groq

class STAREvaluator:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def evaluate(self, text: str):
        prompt = f"Analyze the following interview answer for STAR structure: '{text}'. Return ONLY JSON: {{'situation': bool, 'task': bool, 'action': bool, 'result': bool, 'star_score': 0-10}}"
        res = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return json.loads(res.choices[0].message.content)