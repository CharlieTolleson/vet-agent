"""vet-agent — an AI assistant specialized for veterinarians.

This package will hold the agent's application logic (entrypoints, tools, prompts).
It is currently an empty scaffold.

Conventions (see ../../README.md and ../../CLAUDE.md):
  - All LLM calls route through the LiteLLM proxy at LITELLM_BASE_URL — never call
    provider SDKs directly.
  - Shared knowledge comes from the second brain vault at ~/secondbrain (via Qdrant).
"""

__version__ = "0.0.0"
