# vet-agent

An AI agent app specialized for **veterinarians** — built to help with daily clinical
and practice tasks (patient records, differential diagnoses, drug/dosage lookups,
client communication drafts, and similar).

Part of Charlie's local AI ecosystem. It is its own git repo (sibling of `~/ai`) and
shares two pieces of infrastructure rather than reinventing them:

- **LLM routing** — all model calls go through the LiteLLM proxy at
  `http://localhost:4000/v1` (started by the `~/ai/ai-router` Docker stack). Never call
  provider APIs directly.
- **Second brain** — the shared Obsidian vault at `~/secondbrain` (PARA structure,
  indexed in Qdrant). The vet-agent project notes live at
  `~/secondbrain/Projects/VetAgent/`.

> ⚠️ Clinical-safety note: this is a decision-*support* tool, not a substitute for a
> licensed veterinarian's judgment. Any dosing or diagnostic output must be verified
> against an authoritative source before clinical use.

## Status

Bootstrapped 2026-06-15 — minimal scaffold only, no application logic yet.

## Layout

```
vet-agent/
  src/vet_agent/      Python package (app code goes here)
  tests/              pytest suite
  .env.example        Template for local config (copy to .env)
  requirements.txt    Python dependencies
  CLAUDE.md           Context for Claude Code
```

## Getting started

```bash
cd ~/vet-agent
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # then fill in LITELLM_MASTER_KEY

# Make sure the shared stack is up (LiteLLM, Qdrant, etc.)
cd ~/ai/ai-router && docker compose up -d
```
