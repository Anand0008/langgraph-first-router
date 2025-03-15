"""Smoke tests for langgraph-first-router."""
from src.agent import LangGraphRouter
from src.mock_llm import MockLLM


def _agent():
    return LangGraphRouter(llm=MockLLM(seed=42))


def test_routes_and_answers():
    agent = _agent()
    _result = agent.run("go")
    assert 'a-branch' in _result or 'b-branch' in _result


