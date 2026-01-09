# FastAPI RAG Web API

## Usage

1. Fill in your `.env` file with Azure AI Search and OpenAI credentials.
2. Start the API server:

    uvicorn main:app --reload

3. Send a POST request to `/rag` with JSON body:

```
{
  "user_id": "optional-user-id",
  "prompt": "Your question here",
  "history": [
    {"role": "user", "content": "Previous question"},
    {"role": "assistant", "content": "Previous answer"}
  ]
}
```

- The `history` field is optional and supports follow-up questions.
- The response will include the answer and sources used.

## Dependencies
- fastapi
- uvicorn
- azure-search-documents
- openai
- python-dotenv

## Example .env
```
AZURE_SEARCH_ENDPOINT=https://<your-service>.search.windows.net
AZURE_SEARCH_KEY=your-key
AZURE_SEARCH_INDEX=your-index
OPENAI_API_KEY=your-openai-key
OPENAI_MODEL=gpt-3.5-turbo
```
