import os
from dotenv import load_dotenv
from langchain_openai.chat_models import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage

load_dotenv()

# Get API key from environment
api_key = os.getenv("OPENAI_API_KEY")

# Initialize ChatOpenAI with specific model and API key
chat = ChatOpenAI(
    model="gpt-4o-mini",  # or "gpt-4", "gpt-3.5-turbo", etc.
    api_key=api_key,
    temperature=0.7,
    streaming=True,
)

user_input = input("Enter your message: ")

messages = [
    SystemMessage(content="You are a helpful assistant that generates company names."),
    HumanMessage(content=user_input),
]

for chunk in chat.stream(messages):
    print(chunk.content, end="", flush=True)
