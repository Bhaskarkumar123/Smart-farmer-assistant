from services.language_engine import LanguageEngine

engine = LanguageEngine()

while True:

    text = input("You : ")

    if text.lower() == "exit":
        break

    print("Language :", engine.detect_language(text))