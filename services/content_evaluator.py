import os
import json
from groq import Groq

class ContentEvaluator:
    def __init__(self):
        self.client = Groq(api_key=os.getenv("GROQ_API_KEY"))

    def generate_question(self, role: str, type: str):
        prompt = f"Generate one structured {type} interview question for a {role} position. Return ONLY the question string."
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}]
        )
        return response.choices[0].message.content

    def evaluate(self, question: str, transcript: str, role: str):
        prompt = f"""
        Question: {question}
        Answer: {transcript}
        Role: {role}
        Evaluate relevance, clarity, and depth.
        Return STRICT JSON:
        {{
            "relevance_score": 0-10,
            "clarity_score": 0-10,
            "depth_score": 0-10,
            "strengths": [string],
            "weaknesses": [string],
            "improvement_tips": [string]
        }}
        """
        response = self.client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[{"role": "user", "content": prompt}],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)