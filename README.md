# LangGraph-Style First Router

> Hand-rolled state machine with conditional branching — LangGraph concepts without the dependency.

A minimal state-machine demo inspired by LangGraph's conditional-edge pattern. The LLM picks branch 'a' or 'b' based on the input, then each branch produces its own final answer. The README explains the parallel to real LangGraph conditional edges.

This is a **learning exercise / pattern demo, not a production system.** The default
`MockLLM` returns deterministic canned responses so the agent loop is fully runnable
without any API keys.

## Quickstart

```bash
pip install -r requirements.txt
python -m src.main
```

## Sample Output

```
Done via a-branch.
```

## Architecture

State dict flows through decision node then into branch node.


```
input -> decision (LLM) -> branch_a or branch_b -> final answer (LLM)
```


## Notes

- Uses a deterministic `MockLLM` by default. To swap in a real provider:
  ```python
  from src.mock_llm import MockLLM
  llm = MockLLM.with_real_llm(provider="openai")  # requires OPENAI_API_KEY env var
  ```
- License: MIT.
- Inspired by patterns from the agentic-AI ecosystem; original implementation.
