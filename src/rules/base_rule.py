from abc import ABC, abstractmethod


class RuleViolation(Exception):
    def __init__(self, code: str, message: str):
        self.code = code
        self.message = message
        super().__init__(f"[{code}] {message}")


class BaseRule(ABC):
    code: str
    description: str

    @abstractmethod
    def check(self, ctx):
        pass
