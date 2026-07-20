import json
import urllib.request

cases = [
    ("session-verify", "What is your refund policy?"),
    ("session-verify", "I paid yesterday but my Premium features are still locked"),
    ("session-verify", "This is the third time my order is late, I'm really frustrated"),
    ("session-verify", "What are your support hours?"),
    ("session-verify", "What's the capital of France?"),
]

for i, (session_id, message) in enumerate(cases, 1):
    payload = {"session_id": session_id, "message": message}
    req = urllib.request.Request(
        "http://127.0.0.1:8000/chat",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req) as resp:
        body = resp.read().decode()
    print(f"CASE {i}: {message}")
    print(body)
    print("-" * 80)
