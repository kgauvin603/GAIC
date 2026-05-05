from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RetrievedEvidence:
    source_id: str
    title: str
    uri: str
    excerpt: str
    score: float
    freshness: str | None = None


@dataclass(frozen=True)
class RetrievalRequest:
    query: str
    source_filters: list[str]
    require_citations: bool = True
    max_results: int = 8
