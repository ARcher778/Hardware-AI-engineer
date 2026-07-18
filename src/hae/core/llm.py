"""Provider-independent language-model contract."""

from abc import ABC, abstractmethod


class BaseLLM(ABC):
    """Abstract interface for language-model text generation."""

    @abstractmethod
    def generate(self, prompt: str, *, system_prompt: str | None = None) -> str:
        """Generate text for a prompt.

        Args:
            prompt: User or application prompt to process.
            system_prompt: Optional system-level instruction.

        Returns:
            Generated text.
        """
        raise NotImplementedError
