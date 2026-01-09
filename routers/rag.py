from rag_utils import get_embedding, hybrid_search, build_context_and_sources
from message_utils import prepare_messages

from fastapi import APIRouter
from typing import List, Optional

import openai
import os
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
from dotenv import load_dotenv
from models.rag_models import PromptRequest, RAGResponse

load_dotenv()

router = APIRouter()

AZURE_SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
AZURE_SEARCH_KEY = os.getenv("AZURE_SEARCH_KEY")
AZURE_SEARCH_INDEX = os.getenv("AZURE_SEARCH_INDEX")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-3.5-turbo")

openai.api_key = OPENAI_API_KEY

search_client = SearchClient(
    endpoint=AZURE_SEARCH_ENDPOINT,
    index_name=AZURE_SEARCH_INDEX,
    credential=AzureKeyCredential(AZURE_SEARCH_KEY)
)


@router.post("/rag", response_model=RAGResponse)
async def rag_endpoint(request: PromptRequest):
    embedding = get_embedding(request.prompt)
    # Pass credential for hot reload compatibility
    results = hybrid_search(request.prompt, embedding, top_k=5, credential=search_client._credential)
    context, sources = build_context_and_sources(results)
    messages = prepare_messages(request.prompt, request.history, context, max_history=10)
    response = openai.ChatCompletion.create(
        model=OPENAI_MODEL,
        messages=messages,
        temperature=0.2,
        max_tokens=512
    )
    answer = response.choices[0].message["content"].strip()
    return RAGResponse(answer=answer, sources=sources)
