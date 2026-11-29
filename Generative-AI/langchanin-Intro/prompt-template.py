from langchain_core.prompts import PromptTemplate

template = "Explain{topic} for beginners in simplewords."

prompt = PromptTemplate(
    input_variables=["topic"],
    template=template)

final_prompt = prompt.format(topic="Python Loops")
print(final_prompt)