"""Provider-independent embedding contract."""

from abc import ABC, abstractmethod
from collections.abc import Sequence


class BaseEmbedding(ABC):
    """Abstract interface for converting text into numeric vectors."""

    @abstractmethod
    def embed(self, texts: Sequence[str]) -> list[list[float]]:
        """Embed a sequence of texts.

        Args:
            texts: Input text values to convert into vectors.

        Returns:
            One floating-point vector for each supplied text.
        """
        raise NotImplementedError
