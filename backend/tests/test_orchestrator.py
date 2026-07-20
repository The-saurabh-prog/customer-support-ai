from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agents.orchestrator import merge_answers


def test_merge_answers_sections_billing_and_technical():
    merged = merge_answers(
        ["Billing answer", "Technical answer"],
        ["billing", "technical"],
    )
    assert "Billing" in merged
    assert "Technical" in merged
    assert "Billing answer" in merged
    assert "Technical answer" in merged
