"""Provider-independent vector-store contract."""

from abc import ABC, abstractmethod
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True, slots=True)
class VectorSearchResult:
    """A single vector-store retrieval result.

    Attributes:
        identifier: Unique identifier of the matching record.
        score: Similarity score assigned by the vector store.
        metadata: Optional record metadata returned by the store.
    """

    identifier: str
    score: float
    metadata: Mapping[str, Any]


class BaseVectorStore(ABC):
    """Abstract interface for vector indexing and similarity search."""

    @abstractmethod
    def upsert(
        self,
        identifiers: Sequence[str],
        vectors: Sequence[Sequence[float]],
        metadata: Sequence[Mapping[str, Any]],
    ) -> None:
        """Create or replace vectors and their metadata.

        Args:
            identifiers: Unique record identifiers.
            vectors: Numeric vectors aligned with ``identifiers``.
            metadata: Metadata records aligned with ``identifiers``.
        """
        raise NotImplementedError

    @abstractmethod
    def search(self, vector: Sequence[float], limit: int = 5) -> list[VectorSearchResult]:
        """Retrieve the nearest records for a query vector.

        Args:
            vector: Query vector.
            limit: Maximum number of records to return.

        Returns:
            Search results ordered from most to least relevant.
        """
        raise NotImplementedError
