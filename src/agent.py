"""LangGraphRouter — Routes input through branch a or b via a minimal state machine."""
from __future__ import annotations

from dataclasses import dataclass


@dataclass
class LangGraphRouter:
    llm: object  # MockLLM or real-LLM wrapper

    def run(self, user_input: str) -> str:
        # Minimal state machine: route based on keyword in input
        state = {'input': user_input, 'step': 'start'}
        decision = self.llm.respond(f'Pick branch a or b for: {user_input}')
        branch = 'a' if 'a' in decision.lower() else 'b'
        state['step'] = f'branch_{branch}'
        return self.llm.respond(f'Final answer for branch {branch}: {user_input}')
