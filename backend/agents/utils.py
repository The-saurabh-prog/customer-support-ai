from __future__ import annotations

import os
import re
from pathlib import Path
from typing import Optional

from dotenv import load_dotenv
from openai import OpenAI

PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(PROJECT_ROOT / ".env")


def get_openai_client() -> Optional[OpenAI]:
    api_key = os.getenv("OPENAI_API_KEY", "").strip()
    if not api_key or api_key.lower().startswith("your_"):
        return None
    return OpenAI(api_key=api_key)


def clean_agent_response(text: str) -> str:
    if not text:
        return ""

    cleaned = text.strip()
    cleaned = re.sub(r"(?i)^(i can help with that(?:\.|!|:)?|here is a concise response:|based on the available support policies|based on the retrieved context|customer query:|relevant support context:)\s*", "", cleaned)
    cleaned = re.sub(r"(?i)^(here are the key points|the issue is|the customer is asking|the support answer is)\s*", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" -:")
    return cleaned


def fallback_answer(query: str, context: list[str], agent_name: str) -> str:
    lower_query = query.lower()
    joined_context = " ".join(context).lower()

    if agent_name == "billing":
        if any(term in lower_query for term in ["refund", "payment", "paid", "charge", "invoice", "subscription", "premium"]):
            return "This looks like a billing or access issue. Confirm the payment status, check whether the plan is active, and verify that Premium features have been enabled on the account."
        return "Billing questions usually involve payment confirmation, plan activation, or access to paid features."

    if agent_name == "technical":
        if any(term in lower_query for term in ["lock", "locked", "turn on", "won't", "device", "troubleshoot", "error", "setup", "connect", "power"]):
            return "Start with the basic troubleshooting steps: confirm the power source, restart the device, verify the charger or cable, and check whether the account is linked to the correct plan."
        return "Technical support should focus on setup, connectivity, and troubleshooting steps."

    if agent_name == "product":
        if any(term in lower_query for term in ["laptop", "tablet", "speaker", "camera", "router", "headset", "device"]):
            return "Product guidance should focus on the specific device, its features, and any compatibility or setup requirements."
        return "Product support can explain features, compatibility, and setup expectations."

    if agent_name == "complaint":
        return "I’m sorry for the frustration. I’ll help you move this forward with the most relevant policy or troubleshooting guidance."

    if agent_name == "faq":
        if "refund" in lower_query or "refund policy" in lower_query:
            return "The refund policy covers most unused products returned within 30 days, subject to eligibility and approval."
        if "shipping" in lower_query or "delivery" in lower_query:
            return "Standard shipping usually arrives within 4 to 6 business days in the continental U.S."
        if "warranty" in lower_query:
            return "Most products are covered by a one-year limited warranty for defects in materials or workmanship."
        if "pricing" in lower_query or "subscription" in lower_query:
            return "Support plans are available at Basic, Premium, and Pro tiers, with features that vary by plan."
        return "The support documents cover refunds, shipping, warranties, subscriptions, and general account guidance."

    return "I can help with that."


def call_llm(prompt: str, system_prompt: str, query: Optional[str] = None, context: Optional[list[str]] = None, agent_name: Optional[str] = None) -> str:
    client = get_openai_client()
    if client is None:
        return clean_agent_response(fallback_answer(query or "", context or [], agent_name or "faq"))

    try:
        completion = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            temperature=0.2,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt},
            ],
        )
        content = completion.choices[0].message.content or ""
        return clean_agent_response(content.strip())
    except Exception:
        return clean_agent_response(fallback_answer(query or "", context or [], agent_name or "faq"))
