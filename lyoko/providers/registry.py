from dataclasses import dataclass
import os

from openai import OpenAI

OLLAMA_URL = "http://localhost:11434/v1"


@dataclass(frozen=True)
class ProviderProfile:
    name: str
    base_url: str
    api_key_env: str | None  # None for local inference servers (Ollama, LM Studio, etc.)
    model: str


PROVIDER_REGISTRY: dict[str, ProviderProfile] = {
    "openai": ProviderProfile(
        name="openai",
        base_url="https://api.openai.com/v1",
        api_key_env="OPENAI_API_KEY",
        model="gpt-4o-mini",
    ),
    "gemma4": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="gemma4:latest",
    ),
    "gemma4-26b": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="gemma4:26b",
    ),
    "gemma4-31b": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="gemma4:31b",
    ),
    "gemma3-270m": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="gemma3:270m",
    ),
    "qwen3-coder": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="qwen3-coder:latest",
    ),
    "qwen3.6": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="qwen3.6:35b-a3b",
    ),
    "qwen3.5": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="qwen3.5:122b",
    ),
    "llama3.3": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="llama3.3:70b",
    ),
    "llama3.3-q6": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="llama3.3:70b-instruct-q6_K",
    ),
    "llama3.2": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="llama3.2:latest",
    ),
    "gpt-oss": ProviderProfile(
        name="ollama",
        base_url=OLLAMA_URL,
        api_key_env=None,
        model="gpt-oss:20b",
    ),
}


def build_client(provider: str) -> dict:
    profile = PROVIDER_REGISTRY.get(provider)
    if profile is None:
        raise ValueError(f"Provider '{provider}' not found in PROVIDER_REGISTRY")

    if profile.api_key_env is None:
        api_key = "local"
    else:
        api_key = os.getenv(profile.api_key_env)
        if not api_key:
            raise ValueError(f"Missing required environment variable: {profile.api_key_env}")

    return {
        "client": OpenAI(base_url=profile.base_url, api_key=api_key),
        "model": profile.model,
    }
