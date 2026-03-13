from abc import ABC

from rich.console import Console


class BaseAgent(ABC):
    def __init__(self, role_name: str) -> None:
        self.role_name = role_name
        self.console = Console()

    def log(self, message: str) -> None:
        self.console.print(f"[{self.role_name}] {message}")
