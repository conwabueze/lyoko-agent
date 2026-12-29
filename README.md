# lyoko-agent

A personal AI agent harness built from scratch in Python. I'm building this without an agent framework to understand how production harnesses actually work under the hood—from the raw tool loop up through memory, sandboxing, and observability.

## What Works Right Now

- Raw Python agent `while` loop running locally against Ollama (`gemma4:latest`) via the OpenAI-compatible API
- Pydantic `Message` validation with 1-to-1 `tool_call_id` pairing (supports parallel tool calls and unknown-tool fallbacks)
- Bounded iteration budget (`MAX_STEP`) with a tool-free Grace Call wrap-up so runaway loops exit cleanly
- Byte-stable `SYSTEM_PROMPT` at `messages[0]` + live OpenInference tracing to Arize Phoenix (`OpenAIInstrumentor`)
- Declarative `ProviderProfile` registry (Ollama local models + OpenAI) and System 1 auxiliary model routing (`aux_title`)

## Quick Start

Requires Python 3.14+, [`uv`](https://docs.astral.sh/uv/), and [Ollama](https://ollama.com/) running locally with `gemma4:latest` pulled.

```bash
uv sync
cp .env.example .env
uv run main.py
```

## Roadmap

- [x] **Stage 1:** Core loop, tool-call pairing, iteration budget & grace call, byte-stable prompt caching, Arize Phoenix tracing
- [x] **Stage 2:** Provider layer (Ollama, LM Studio, OpenAI, Gemini) & System 1 / System 2 auxiliary routing
- [ ] **Stage 3:** Tool registry, inline vs. external tools, and scoped permissions *(up next)*
- [ ] **Stage 4:** Durable checkpoints, Event Stream, and Postgres + `pgvector` hybrid memory
- [ ] **Stage 5:** 2-layer context compaction, repetition guards, and mid-loop steering
- [ ] **Stage 6:** Multi-surface gateways (CLI, Telegram/Discord, Web UI), Docker sandbox, and MCP server
- [ ] **Stage 7:** Self-evolving skills, Phoenix eval/certification loop, CI gates, and cloud deployment

## References

- [NousResearch/hermes-agent](https://github.com/NousResearch/hermes-agent) — primary reference architecture
- [All-Hands-AI/OpenHands](https://github.com/All-Hands-AI/OpenHands) — Event Stream & Context Condenser patterns
- [badlogic/pi-mono](https://github.com/badlogic/pi-mono) — clean 3-layer harness separation
- [Arize Phoenix](https://github.com/Arize-ai/phoenix) — OpenInference tracing & evaluation
