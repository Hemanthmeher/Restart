from .transcript import Transcriber
from .filler import FillerDetector
from .speech_analysis import SpeechAnalyzer
from .star_evaluator import STAREvaluator
from .content_evaluator import ContentEvaluator
from .grammar import GrammarEvaluator

class Aggregator:
    async def process(self, audio_path, question, role):
        # 1. Base Transcription
        ts_engine = Transcriber()
        ts_data = ts_engine.transcribe(audio_path)
        text = ts_data['text']
        
        # 2. Extract Metrics
        filler_data = FillerDetector().detect(text)
        speech_data = SpeechAnalyzer().analyze(audio_path)
        
        # 3. LLM Evaluators (Groq)
        star = STAREvaluator().evaluate(text)
        content = ContentEvaluator().evaluate(question, text, role)
        grammar = GrammarEvaluator().evaluate(text)
        
        # 4. Scoring Logic
        wpm = (len(text.split()) / (ts_data['duration'] / 60)) if ts_data['duration'] > 0 else 0
        speech_rate_score = 10 if 110 <= wpm <= 160 else 6
        
        conf_score = (0.35 * speech_rate_score) + \
                     (0.35 * max(0, 10 - speech_data['hesitations'])) + \
                     (0.30 * min(10, speech_data['energy_variance'] * 1000))

        final_score = (0.30 * content['relevance_score']) + \
                      (0.15 * content['clarity_score']) + \
                      (0.15 * star['star_score']) + \
                      (0.15 * conf_score) + \
                      (0.10 * grammar['grammar_score']) + \
                      (0.10 * (10 - (filler_data['filler_density'] * 100))) + \
                      (0.05 * content['depth_score'])

        return {
            "overall_score": round(final_score, 1),
            "transcript": text,
            "breakdown": {
                "relevance": content['relevance_score'],
                "clarity": content['clarity_score'],
                "structure": star['star_score'],
                "confidence": round(conf_score, 1),
                "fluency": round(10 - (filler_data['filler_density'] * 100), 1),
                "grammar": grammar['grammar_score'],
                "depth": content['depth_score']
            },
            "feedback": {
                "strengths": content['strengths'],
                "weaknesses": content['weaknesses'],
                "tips": content['improvement_tips']
            }
        }