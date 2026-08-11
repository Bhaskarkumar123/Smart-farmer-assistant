from services.intent_engine import IntentEngine
from services.knowledge_engine import KnowledgeEngine

intent=IntentEngine()
knowledge=KnowledgeEngine()

while True:

    text=input("You : ")

    if text=="exit":
        break

    i=intent.detect_intent(text)

    print("Intent :",i)

    print("Answer :",knowledge.search(i,text))