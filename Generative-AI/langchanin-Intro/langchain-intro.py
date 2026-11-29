import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import SecretStr
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_openai import ChatOpenAI  # type: ignore[import-not-found]

load_dotenv(Path(__file__).with_name(".env"))

openrouter_api_key = os.getenv("OPENROUTER_API_KEY")
if not openrouter_api_key:
    raise RuntimeError("Set OPENROUTER_API_KEY in the .env file.")

temperature = float(os.getenv("OPENAI_TEMPERATURE", "0"))

prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You are a helpful support assistant. Summarize the ticket in exactly two lines.",
    ),
    ("human", "Summarise this ticket in 2 lines: {ticket}"),
])

chat = ChatOpenAI(
    model=os.getenv("OPENROUTER_MODEL", "openai/gpt-4o-mini"),
    api_key=SecretStr(openrouter_api_key),
    base_url=os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1"),
    temperature=temperature,
)

chain = prompt | chat | StrOutputParser()
print(chain.invoke({"ticket": "My order #123 arrived damaged..."}))
print(f"Temperature: {temperature}")

# Good habits
# Keep API keys in environment variables (.env), never in code.
#
# Use temperature=0 for factual/repeatable tasks, higher for creative tasks.
#
# Use batch to process many records and stream for chat UIs.