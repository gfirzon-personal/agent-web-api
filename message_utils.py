from typing import Optional, List

def prepare_messages(prompt: str, history: Optional[list], context: str, max_history: int = 10) -> list:
    messages = []
    if history:
        trimmed_history = history[-max_history:]
        messages.extend(trimmed_history)
    messages.append({"role": "user", "content": prompt})
    system_prompt = (
        "You are an AI assistant using the following context to answer user questions. "
        "If the answer is not in the context, say you don't know.\nContext:\n" + context
    )
    messages.insert(0, {"role": "system", "content": system_prompt})
    return messages
