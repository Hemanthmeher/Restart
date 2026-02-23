import re

class FillerDetector:
    def __init__(self):
        self.filler_words = ["um", "uh", "like", "actually", "basically", "you know", "so"]

    def detect(self, text: str):
        text_lower = text.lower()
        found_map = {}
        total_count = 0
        
        for word in self.filler_words:
            # Use regex to find whole words only
            count = len(re.findall(r'\b' + re.escape(word) + r'\b', text_lower))
            if count > 0:
                found_map[word] = count
                total_count += count
        
        word_count = len(text.split())
        density = total_count / word_count if word_count > 0 else 0
        
        return {
            "filler_count": total_count,
            "filler_density": density,
            "filler_words_found": found_map
        }