from services.intent_engine import IntentEngine
from services.language_engine import LanguageEngine
from services.knowledge_engine import KnowledgeEngine
from services.response_engine import ResponseEngine

intent = IntentEngine()
language = LanguageEngine()
knowledge = KnowledgeEngine()
response = ResponseEngine()

while True:

    text = input("You : ")

    if text == "exit":
        break

    detected_intent = intent.detect_intent(text)

    detected_language = language.detect_language(text)

    data = knowledge.search(detected_intent, text)

    print()

    print(response.generate(
        detected_intent,
        data,
        detected_language
    ))

    print()