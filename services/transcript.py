import whisper

class Transcriber:
    def __init__(self):
        # 'tiny' is mandatory for 512MB RAM free tiers
        self.model = whisper.load_model("tiny")

    def transcribe(self, audio_path: str):
        result = self.model.transcribe(audio_path)
        return {
            "text": result['text'].strip(),
            "duration": result.get('segments', [-1])[-1].get('end', 0) if result.get('segments') else 0
        }