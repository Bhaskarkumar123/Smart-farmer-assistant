"""
Smart Farmer AI
Intent Detection Engine
"""

class IntentEngine:

    def __init__(self):

        self.intent_keywords = {

            "crop": [
                "crop",
                "rice",
                "wheat",
                "maize",
                "corn",
                "paddy",
                "tomato",
                "potato",
                "onion",
                "cotton",
                "vegetable"
            ],

            "disease": [
                "disease",
                "leaf",
                "spot",
                "blight",
                "fungus",
                "infection",
                "yellow",
                "virus",
                "pest"
            ],

            "fertilizer": [
                "fertilizer",
                "urea",
                "dap",
                "npk",
                "potash",
                "compost",
                "manure"
            ],

            "weather": [
                "weather",
                "rain",
                "temperature",
                "humidity",
                "forecast",
                "climate"
            ],

            "scheme": [
                "scheme",
                "subsidy",
                "pm kisan",
                "insurance",
                "loan",
                "government"
            ]
        }

    def detect_intent(self, text):

        text = text.lower()

        for intent, words in self.intent_keywords.items():

            for word in words:

                if word in text:

                    return intent

        return "general"