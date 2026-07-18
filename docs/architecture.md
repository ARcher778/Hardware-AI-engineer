# Hardware AI Engineer Architecture

## Purpose

HAE uses Clean Architecture to keep hardware-domain workflows independent from frameworks,
LLM vendors, persistence systems, and environment details. Sprint 1 defines the boundaries;
it deliberately contains no datasheet parsing or hardware business rules.

## Layers and dependency direction

```text
Entry point / adapters
        |
        v
Application boundaries (agents, parsers, rag, tools)
        |
        v
Core contracts and domain models
        ^
        |
Infrastructure implementations (future)
```

Dependencies point inward only. `core` must not import a concrete provider, parser, database,
or application module. Implementations depend on the contracts they satisfy, not the reverse.

## Module responsibilities

| Module | Responsibility in Sprint 1 |
| --- | --- |
| `config` | Load validated settings from environment variables and `.env`. |
| `core` | Define LLM, embedding, vector-store, and agent contracts; provide logging. |
| `agents` | Future orchestration/use-case implementations. |
| `parsers` | Future source-document parsing adapters; no parsing is implemented. |
| `rag` | Future retrieval and indexing use cases. |
| `models` | Future domain entities, value objects, and DTOs. |
| `prompts` | Future prompt templates and prompt policies. |
| `tools` | Future external action adapters. |
| `utils` | Small dependency-free helpers only; avoid business logic. |

## Contract design

`BaseAgent`, `BaseLLM`, `BaseEmbedding`, and `BaseVectorStore` are abstract interfaces.
Application code should depend on these types through constructor injection. Concrete adapters
will live at the outer edge of the system and can be replaced without changing use cases.

Each interface is intentionally generic in Sprint 1. Domain-specific request/response models
should be introduced in `models` only when a real use case needs them.

## Configuration and runtime

`Config` is a `pydantic-settings` model. It reads `HAE_`-prefixed environment variables,
then validates them at the boundary. `Logger.configure()` configures the process logger once;
modules obtain named loggers through `Logger.get_logger()`.

## Quality rules

- Use Python 3.12+ and complete type annotations for public code.
- Write Google-style docstrings for modules, public classes, and public functions.
- Keep imports acyclic and respect the inward dependency rule.
- Keep provider SDKs and I/O behind a core interface.
- Add unit tests alongside each new behavior.
