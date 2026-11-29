# Generative: create text
from langchain_openai import ChatOpenAI
llm = ChatOpenAI(model="gpt-4o-mini")
print(llm.invoke("Write a polite reply to a late-delivery complaint").content)
Remember
Traditional AI = predict / classify. Generative AI = create.

Generative AI needs guardrails: review, grounding with real data, and human checks for important outputs.