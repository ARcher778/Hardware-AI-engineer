# Hardware AI Engineer

Hardware AI Engineer (HAE) is a Python platform for hardware-engineering AI workflows.
Sprint 1 establishes its production-quality foundation only; hardware business logic,
datasheet parsing, provider integrations, and retrieval workflows are intentionally absent.

## Requirements

- Python 3.12 or newer

## Quick start

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
cp .env.example .env
python main.py
```

Expected output:

```text
Hardware AI Engineer is ready.
```

## Project layout

- `src/hae/config`: environment-backed application settings.
- `src/hae/core`: stable interfaces and cross-cutting runtime services.
- `src/hae/agents`, `parsers`, `rag`, `models`, `prompts`, `tools`, `utils`: explicit
  extension boundaries for future sprints.
- `tests`: automated tests.
- `docs`: architecture and engineering documentation.
- `examples`: executable usage examples as the public API grows.
- `knowledge`: curated project knowledge assets.

See [the architecture document](docs/architecture.md) for dependency rules and extension guidance.
