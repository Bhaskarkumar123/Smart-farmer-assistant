from services.intent_engine import IntentEngine

engine = IntentEngine()

while True:

    text = input("You : ")

    if text.lower() == "exit":
        break

    print("Intent :", engine.detect_intent(text))