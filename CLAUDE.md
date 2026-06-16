# vet-agent — Claude Code Context

AI agent app specialized for **veterinarians** (animal-care clinicians). Goal: help with
daily tasks — patient records, differential diagnoses, drug/dosage lookups, client
communication drafts, and similar workflows.

Standalone git repo, sibling of `~/ai`. Shares infrastructure with the rest of Charlie's
AI ecosystem instead of duplicating it.

## Shared infrastructure (do not reinvent)

- **LLM calls → LiteLLM proxy.** Route every model call through
  `http://localhost:4000/v1` (started by `cd ~/ai/ai-router && docker compose up -d`).
  Never call provider APIs directly.

  ```python
  from openai import OpenAI
  import os

  client = OpenAI(
      base_url=os.getenv("LITELLM_BASE_URL", "http://localhost:4000/v1"),
      api_key=os.environ["LITELLM_MASTER_KEY"],  # from ~/ai/ai-router/.env
  )
  ```

- **Second brain.** Shared Obsidian vault at `~/secondbrain` (PARA structure, indexed in
  Qdrant at `http://localhost:6333`, collection `second_brain`). This project's notes live
  at `~/secondbrain/Projects/VetAgent/`. Reuse `~/ai/agents/_shared/qdrant_client.py`
  (`search_second_brain()`) patterns rather than writing new Qdrant glue.

## Clinical-safety guardrail

This is decision-**support**, not a replacement for a licensed veterinarian. Any dosing,
diagnostic, or treatment output must be presented as something to verify against an
authoritative source — never as definitive medical instruction.

## Layout

| Path | Purpose |
|------|---------|
| `src/vet_agent/` | Application code (package) |
| `tests/` | pytest suite |
| `.env.example` | Config template — copy to `.env` (gitignored) |

## Status

Bootstrapped 2026-06-15 — minimal scaffold, no application logic yet.
