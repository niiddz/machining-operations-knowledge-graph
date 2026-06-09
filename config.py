import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from tavily import TavilyClient
from sentence_transformers import SentenceTransformer

load_dotenv()

#  ENV VARIABLES
API_KEY = os.getenv("AZURE_API_KEY")
ENDPOINT = os.getenv("AZURE_ENDPOINT")
API_VERSION = os.getenv("AZURE_API_VERSION")

# KEEP THIS OUTSIDE (IMPORTANT)
DEPLOYMENT = os.getenv("AZURE_DEPLOYMENT_NAME")

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

#  CLIENT (NO DEPLOYMENT HERE)
client = AzureOpenAI(
    api_key=API_KEY,
    api_version=API_VERSION,
    azure_endpoint=ENDPOINT
)

tavily = TavilyClient(api_key=TAVILY_API_KEY)

embedding_model = SentenceTransformer('all-MiniLM-L6-v2')