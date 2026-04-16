# Phase 8 Research

Status: completed
Phase: `Phase 8 - V0 Runtime Foundation`

## P8-T1 Stack And Layout Decision

Decision: use a dependency-light Python runtime package with a CLI-first interface for Phase 8.

Chosen layout:

| Path | Role |
| --- | --- |
| `runtime/codex_brain_runtime/` | Runtime package code |
| `tests/` | Unit tests and sample markdown vault fixtures |
| `codex-brain-runtime.json` | Local runtime configuration |
| `runtime/README.md` | Developer command reference |
| `pyproject.toml` | Python package metadata and future install shape |

Local run command:

```bash
PYTHONPATH=runtime python3 -m codex_brain_runtime health
```

Test command:

```bash
PYTHONPATH=runtime python3 -m unittest discover -s tests
```

## Why Python For V0

Python is a conservative Phase 8 choice because:

- the first runtime work is local file inspection, markdown parsing, diffs, and testable safety primitives;
- Python 3.12 is already available in the workspace;
- the standard library is enough for config loading, path safety, unified diffs, JSON output, CLI commands, and unit tests;
- avoiding dependency installation reduces setup friction and keeps Phase 8 runnable under restricted network conditions;
- later VPS chat/API work can wrap this core package instead of replacing it.

## Alternatives Considered

### TypeScript/Node

TypeScript remains a reasonable later choice for the private chat surface, but Phase 8 does not need browser UI code yet. Adding a Node toolchain now would introduce dependency and package-manager decisions before the local markdown runtime is proven.

### Python Web Framework Now

FastAPI, Flask, or similar frameworks may be useful in later phases, but Phase 8 only needs a local health check, manifest generation, vault adapter, and writeback safety primitives. Adding a web framework now would expand surface area before it is needed.

## Runtime Config Shape

`codex-brain-runtime.json` defines:

- vault root;
- active phase directory;
- top-level project artifacts;
- runtime logs directory;
- external side-effect reachability flag.

The default Phase 8 config explicitly sets `external_side_effects_enabled` to `false`.

## Markdown Adapter Shape

The adapter supports:

- vault-root path resolution with path traversal rejection;
- markdown reads;
- frontmatter splitting without interpreting or rewriting metadata;
- frontmatter-preserving body updates;
- markdown file listing under configured directories.

Frontmatter preservation matters because Obsidian-compatible markdown metadata must not be corrupted during routine body edits.

## Artifact Discovery Shape

Artifact discovery intentionally produces a bounded manifest rather than a broad content dump.

The manifest includes:

- root artifact presence, size, and modified time;
- active phase artifact records;
- runtime log records;
- explicit `external_side_effects_reachable: false`.

Phase 9 can use this manifest as one input to context-packet assembly.

## Writeback Safety Shape

Phase 8 writeback safety includes:

- dry-run by default;
- unified diff preview;
- explicit local-filesystem-only result records;
- append-only correction primitive;
- path traversal rejection inherited from the markdown adapter.

This does not replace later capability records or confirmation rules. It creates the local primitive that later phases can wrap with context, routing, logging, and approval checks.

## GitHub Repository

The project repository is `https://github.com/Eco-Basics/Codex-Brain.git`.

The local workspace has been initialized as a git repository on branch `main` with `origin` set to that repo. No push was performed during Phase 8 execution.

## P8 Finding

Codex Brain now has a small runnable local runtime foundation. The important implementation choice is to keep the first runtime layer boring: deterministic local file primitives, JSON outputs, tests, and dry-run writeback before adding model calls, chat UI, background jobs, or external capabilities.
