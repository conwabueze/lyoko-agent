from lyoko.core.tracing import tracer
from lyoko.providers.registry import build_client

@tracer.chain(name="aux_title")
def generate_title(user_message: str, provider_name: str = "gemma4") -> str:
    """Generates a title for a user message using an auxiliary provider."""

    bundle = build_client(provider_name)
    client = bundle["client"]
    model = bundle["model"]

    messages = [
        {"role": "system", "content": "Write a concise 3 to 5 word title for this message. Return only the title."},
        {"role": "user", "content": user_message}
    ]

    response = client.chat.completions.create(
            model=model, messages=messages, 
        ).choices[0].message
    
    return (response.content or "").strip()
    
    
    