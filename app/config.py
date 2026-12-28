import os
import certifi
from dotenv import load_dotenv
from langchain_cohere import ChatCohere

load_dotenv()

os.environ["SSL_CERT_FILE"] = certifi.where()
os.environ["REQUESTS_CA_BUNDLE"] = certifi.where()

cohere_api = os.getenv("COHERE_API_KEY")
model = os.getenv("COHERE_MODEL")

if not cohere_api:
    raise ValueError("Cohere API key is missing. Please it in .env file.")
if not model:
    raise ValueError("Cohere model is missing. Please add it in .env file.")

llm = ChatCohere(cohere_api_key=cohere_api, model=model)
