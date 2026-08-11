"""
Smart Farmer AI
Language Detection Engine
"""

import re

class LanguageEngine:

    def __init__(self):

        # Common Hinglish words
        self.hinglish_words = [

            "kya","kaise","hai","karna","mera","mere",
            "tum","kitna","kaun","kyun","kab","kahan",
            "fasal","beej","kheti","mitti","pani",
            "barish","rog","ilaaj","kisan","upyog"

        ]

    def detect_language(self, text):

        text = text.strip().lower()

        # Hindi Unicode
        if re.search(r'[\u0900-\u097F]', text):
            return "hindi"

        words = text.split()

        hinglish_score = 0

        for word in words:

            if word in self.hinglish_words:
                hinglish_score += 1

        if hinglish_score >= 2:
            return "hinglish"

        return "english"