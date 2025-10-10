"""Simple CLI for LangGraph."""
from __future__ import annotations
import argparse

def greet(name: str) -> str:
    """Return a greeting for name."""
    return f"Hello, {name}!"

def main() -> None:
    parser = argparse.ArgumentParser(description="LangGraph demo CLI")
    parser.add_argument("--name", "-n", default="World", help="Name to greet")
    args = parser.parse_args()
    print(greet(args.name))

if __name__ == "__main__":
    main()
