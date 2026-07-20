from __future__ import annotations

from typing import List

from .utils import call_llm

SYSTEM_PROMPT = (
    "You are TechMart Complaint Support. Respond with empathy, acknowledge the customer's frustration, and de-escalate the situation. "
    "Use the provided context to offer concrete next steps and avoid sounding dismissive."
)


def handle(query: str, context: List[str]) -> str:
    context_block = "\n\n".join(context) if context else "No specific policy context was retrieved."
    prompt = f"Customer query: {query}\n\nRelevant support context:\n{context_block}"
    return call_llm(prompt, SYSTEM_PROMPT, query=query, context=context, agent_name="complaint")
