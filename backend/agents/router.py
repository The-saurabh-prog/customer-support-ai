from __future__ import annotations

import json
from typing import List

from .utils import call_llm

VALID_CATEGORIES = ["billing", "technical", "product", "complaint", "faq"]


def classify_intent(query: str) -> List[str]:
    system_prompt = (
        "You are a strict support intent router. Choose one or more labels from this list: "
        f"{', '.join(VALID_CATEGORIES)}. "
        "Use one category for simple single-intent questions. Use multiple categories only when the message clearly contains two different support concerns. "
        "FAQ is only for questions about the company or support process in general, such as hours, contact info, returns/exchanges policy, or how to use the support portal. "
        "Do not use FAQ for questions about a specific product feature, plan comparison, subscription change, or how to operate a device. "
        "Use product for product features, compatibility, and plan comparisons; use billing for subscription changes or billing actions; and use technical for device troubleshooting and setup. "
        "Examples: 'What is your refund policy?' -> ['faq']; 'How long does shipping take?' -> ['faq']; "
        "'What's the difference between your Basic and Pro plans?' -> ['product']; "
        "'How do I reset my device to factory settings?' -> ['technical']; "
        "'Do you have a mobile app version?' -> ['product']; "
        "'Can I upgrade my subscription mid-cycle?' -> ['billing']; "
        "'What's your return address for exchanges?' -> ['faq']; "
        "'My laptop won't connect to Wi-Fi.' -> ['technical']; 'I need help with my subscription and a refund.' -> ['billing']; "
        "'I paid yesterday but my Premium features are still locked.' -> ['billing', 'technical']; "
        "Return only a valid JSON array of category names from the list."
    )
    prompt = f"Classify this customer support query: {query}"
    answer = call_llm(prompt, system_prompt, query=query, agent_name="faq")

    try:
        parsed = json.loads(answer)
        if isinstance(parsed, list):
            cleaned = [item.lower() for item in parsed if isinstance(item, str)]
            return [item for item in cleaned if item in VALID_CATEGORIES]
    except Exception:
        pass

    lowered = query.lower()
    matched: List[str] = []

    faq_terms = ["refund policy", "policy", "warranty", "shipping", "hours", "contact", "support portal", "return address", "exchange", "faq", "what is your", "how long does"]
    billing_terms = ["paid", "payment", "charge", "billing", "invoice", "subscription", "premium", "refund", "upgrade", "mid-cycle", "renew", "cancel"]
    technical_terms = ["lock", "locked", "technical", "device", "won't", "not turn", "troubleshoot", "error", "setup", "power", "connect", "access", "reset", "factory settings", "factory reset", "operate", "turn on"]
    product_terms = ["product", "model", "compatible", "series", "line", "laptop", "tablet", "speaker", "camera", "router", "headset", "mobile app", "app version", "difference between", "basic", "pro", "plans", "plan", "pricing"]
    complaint_terms = ["angry", "upset", "frustrated", "bad", "terrible", "hate", "issue", "problem"]

    has_faq = any(term in lowered for term in faq_terms)
    has_billing = any(term in lowered for term in billing_terms)
    has_technical = any(term in lowered for term in technical_terms)
    has_product = any(term in lowered for term in product_terms)
    has_complaint = any(term in lowered for term in complaint_terms)

    is_plan_comparison = ("difference between" in lowered or ("basic" in lowered and "pro" in lowered)) and not any(term in lowered for term in ["upgrade", "mid-cycle", "renew", "cancel", "subscription"])
    if is_plan_comparison:
        has_product = True
        has_billing = False

    if has_faq:
        matched.append("faq")
    if has_billing:
        matched.append("billing")
    if has_technical:
        matched.append("technical")
    if has_product:
        matched.append("product")
    if has_complaint:
        matched.append("complaint")

    if not matched:
        matched = ["faq"]

    if len(matched) > 2:
        matched = matched[:2]

    # Keep single-intent FAQ questions focused on FAQ only when they are about company/support-process policy.
    if "faq" in matched and "billing" in matched and any(term in lowered for term in ["refund policy", "policy", "shipping", "warranty", "hours", "contact", "return address", "exchange"]):
        matched = ["faq"]

    # Keep billing + technical only when the query clearly spans both concerns.
    if "billing" in matched and "technical" in matched and not any(term in lowered for term in ["paid", "payment", "premium", "locked", "access", "upgrade", "mid-cycle"]):
        matched = ["billing"]

    # Prevent product-plan questions and device-operation questions from falling back to FAQ.
    if "faq" in matched and ("plan" in lowered or "plans" in lowered or "pricing" in lowered or "difference between" in lowered or "mobile app" in lowered or "app version" in lowered or "reset" in lowered or "factory settings" in lowered or "factory reset" in lowered or "device" in lowered):
        matched = [tag for tag in matched if tag != "faq"]
        if "product" in matched:
            matched = ["product"]
        elif "technical" in matched:
            matched = ["technical"]
        elif not matched:
            matched = ["faq"]

    return matched
