"""Base contract for application agents."""

from abc import ABC, abstractmethod
from typing import Any


class BaseAgent(ABC):
    """Abstract application agent contract.

    Agents coordinate a single application use case. Concrete agents belong in
    the ``hae.agents`` package and receive their dependencies through injection.
    """

    @abstractmethod
    def run(self, request: Any) -> Any:
        """Execute the agent's use case.

        Args:
            request: A use-case-specific request object.

        Returns:
            A use-case-specific result object.
        """
        raise NotImplementedError
