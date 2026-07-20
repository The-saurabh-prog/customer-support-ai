from __future__ import annotations

from typing import List

from .utils import call_llm

SYSTEM_PROMPT = (
    "You are TechMart Product Support. Help customers understand product features, compatibility, and product-specific guidance. "
    "Use the retrieved context and keep the answer practical and concise."
)


def handle(query: str, context: List[str]) -> str:
    context_block = "\n\n".join(context) if context else "No specific policy context was retrieved."
    prompt = f"Customer query: {query}\n\nRelevant support context:\n{context_block}"
    return call_llm(prompt, SYSTEM_PROMPT, query=query, context=context, agent_name="product")
