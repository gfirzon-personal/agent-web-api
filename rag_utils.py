import openai
from azure.search.documents import SearchClient
from typing import Optional, Tuple, List
import os

AZURE_SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
AZURE_SEARCH_KEY = os.getenv("AZURE_SEARCH_KEY")
AZURE_SEARCH_INDEX = os.getenv("AZURE_SEARCH_INDEX")

search_client = SearchClient(
    endpoint=AZURE_SEARCH_ENDPOINT,
    index_name=AZURE_SEARCH_INDEX,
    credential=None  # To be set in routers/rag.py for AzureKeyCredential
)

def get_embedding(text: str) -> list:
    embedding_response = openai.Embedding.create(
        input=text,
        model="text-embedding-ada-002"
    )
    return embedding_response["data"][0]["embedding"]

def hybrid_search(query: str, embedding: list, top_k: int = 5, credential=None):
    # Set credential if provided (for FastAPI hot reload compatibility)
    if credential:
        search_client._client._config.credential = credential
    return search_client.search(
        search_text=query,
        top=top_k,
        vector={
            "value": embedding,
            "fields": "embedding",
            "k": top_k
        },
        query_type="semantic",
        semantic_configuration_name="default"
    )

def build_context_and_sources(results) -> Tuple[str, List[str]]:
    context_chunks = []
    sources = []
    for doc in results:
        content = doc["content"] if "content" in doc else str(doc)
        context_chunks.append(content)
        sources.append(doc.get("source", "unknown"))
    return "\n".join(context_chunks), sources
