import librosa
import numpy as np

class SpeechAnalyzer:
    def analyze(self, audio_path: str):
        y, sr = librosa.load(audio_path)
        duration = librosa.get_duration(y=y, sr=sr)
        
        # Energy variation (RMS)
        rms = librosa.feature.rms(y=y)[0]
        energy_variance = np.var(rms)
        
        # Silence/Hesitation detection
        intervals = librosa.effects.split(y, top_db=25)
        hesitations = len(intervals) - 1
        
        return {
            "hesitations": max(0, hesitations),
            "energy_variance": float(energy_variance),
            "duration": duration
        }