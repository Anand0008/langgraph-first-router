"""Entry point for langgraph-first-router.

Run: ``python -m src.main``
"""
from __future__ import annotations

from src.agent import LangGraphRouter
from src.mock_llm import MockLLM


def main() -> None:
    llm = MockLLM(seed=53)
    agent = LangGraphRouter(llm=llm)
    print(agent.run('go'))


if __name__ == "__main__":
    main()
