from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from retrieve import retrieve


def print_results(query: str, results: list[dict], k: int) -> None:
    print(f"\nTop {len(results)} results for: {query}\n")
    for index, item in enumerate(results, start=1):
        print(f"{index}. Score: {item['score']}")
        print(f"   Source: {item['source']}")
        print(f"   Text: {item['text'][:500]}\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Simple retrieval CLI for TechMart knowledge base")
    parser.add_argument("--query", action="append", dest="queries", help="Question to run. Repeat for multiple queries.")
    parser.add_argument("--k", type=int, default=4, help="Number of results to return")
    args = parser.parse_args()

    if args.queries:
        for query in args.queries:
            results = retrieve(query, k=args.k)
            print_results(query, results, args.k)
        return

    print("TechMart retrieval CLI")
    print("Type a question and press Enter. Type 'exit' to quit.\n")
    while True:
        query = input("Question: ").strip()
        if query.lower() in {"exit", "quit"}:
            break
        results = retrieve(query, k=args.k)
        print_results(query, results, args.k)


if __name__ == "__main__":
    main()
