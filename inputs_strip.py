# smartInputs - https://github.com/pydev10/smartInputs
# Copyright (c) 2026 pydev10
# SPDX-License-Identifier: LicenseRef-PolyForm-Internal-Use-1.0.0

# Tracks input history for `inputs.ask()`, `inputs.all`, and `inputs.any` (strip version)
class _InputMatcher:
    def __init__(self, history, match_all):
        self.history = history
        self.match_all = match_all

    def __eq__(self, value):
        if not self.history or not isinstance(value, str):
            return False

        value = value.strip()

        if self.match_all:
            return all(
                isinstance(answer, str) and answer.strip() == value
                for answer in self.history
            )
        return any(
            isinstance(answer, str) and answer.strip() == value
            for answer in self.history
        )

class InputsTracker:
    def __init__(self):
        self.history = []

    def ask(self, prompt_text):
        try:
            # ↓ DO NOT REMOVE: This is the fix to that bug where the string from the .ask() function get overriden by by other .ask() function
            print(prompt_text, end="", flush=True) 
                       
            answer = input()
            self.history.append(answer)
            return answer

        except KeyboardInterrupt:
            return None

    def reset(self):
        self.history.clear()
    
    @property
    def all(self):
        return _InputMatcher(self.history, match_all=True)

    @property
    def any(self):
        return _InputMatcher(self.history, match_all=False)
