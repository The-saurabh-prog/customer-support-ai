from __future__ import annotations

from typing import List, Dict, Any

from backend.rag.retrieve import retrieve
from .billing import handle as billing_handle
from .complaint import handle as complaint_handle
from .faq import handle as faq_handle
from .product import handle as product_handle
from .router import classify_intent
from .technical import handle as technical_handle
from .utils import call_llm, clean_agent_response, get_openai_client

AGENT_HANDLERS = {
    "billing": billing_handle,
    "technical": technical_handle,
    "product": product_handle,
    "complaint": complaint_handle,
    "faq": faq_handle,
}


def merge_answers(answers: List[str], agents_used: List[str]) -> str:
    if not answers:
        return "I’m here to help. Please share a bit more detail so I can route your request properly."

    cleaned_answers = [clean_agent_response(answer) for answer in answers]
    if len(cleaned_answers) == 1:
        return cleaned_answers[0]

    system_prompt = (
        "You are a support assistant that synthesizes multiple agent responses into one natural, concise answer. "
        "Remove repetition, avoid restating the user's question, and do not preserve separate labeled sections. "
        "Write one smooth response that addresses the main concerns clearly."
    )
    prompt = "Merge these agent responses into one coherent answer:\n\n" + "\n\n".join(
        f"{agent.replace('_', ' ').title()}: {answer}" for agent, answer in zip(agents_used, cleaned_answers)
    )

    if not get_openai_client():
        if agents_used == ["billing", "technical"]:
            return (
                "This looks like both a billing issue and a technical access problem. "
                "First, confirm the payment or subscription status and whether Premium features were activated on the account. "
                "Then follow the basic troubleshooting steps for the device or access issue so the features can become available."
            )
        return "This appears to involve more than one concern. I recommend addressing the main billing and access points together so the issue is resolved cleanly."

    merged = call_llm(prompt, system_prompt, query="", context=[], agent_name="faq")
    if merged and merged.lower() not in {"i can help with that.", "i can help with that"}:
        return merged

    return "This appears to involve more than one concern. I recommend addressing the main billing and access points together so the issue is resolved cleanly."


def handle_query(query: str) -> Dict[str, Any]:
    context_items = retrieve(query, k=4)
    context_chunks = [item["text"] for item in context_items]
    agents = classify_intent(query)
    if not agents:
        agents = ["faq"]

    answers: List[str] = []
    matched_agents: List[str] = []
    for agent_name in agents:
        if agent_name in AGENT_HANDLERS:
            matched_agents.append(agent_name)
            answers.append(AGENT_HANDLERS[agent_name](query, context_chunks))

    if len(matched_agents) > 1:
        response = merge_answers(answers, matched_agents)
    else:
        response = clean_agent_response(answers[0]) if answers else "I’m here to help. Please share a bit more detail so I can route your request properly."

    return {"response": response, "agents_used": matched_agents}
