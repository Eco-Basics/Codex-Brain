# Codex Brain

Status: Active
Created: 2026-04-11

## Purpose

Codex Brain is a VPS-hosted companion and second-brain system built around Obsidian-compatible markdown, truth-first interaction, explicit capability boundaries, and durable cross-session continuity.

## Current Focus

- Project setup, design-phase validation, Phase 8 runtime foundation, Phase 9 context/model-routing engine, Phase 10 private chat surface, Phase 11 writeback/capability governance, Phase 12 operating workflows, Phase 13 ingestion, and Phase 14 deployment hardening are complete.
- The private runtime is deployed on the VPS under `/opt/codex-brain`, runs as systemd service `codex-brain`, and is reachable through SSH tunnel access to `127.0.0.1:8765`.
- The next roadmap focus is to define or confirm Phase 15 before advancing `STATE.md`.

## Read First

1. [HANDOFF.md](HANDOFF.md)
2. [STATE.md](STATE.md)
3. [ROADMAP.md](ROADMAP.md)
4. [docs/foundation/intent.md](docs/foundation/intent.md)
5. [docs/foundation/framework-reference.md](docs/foundation/framework-reference.md)

## Core Constraints

- Durable memory stays markdown/text-only.
- Obsidian is the source of truth for long-lived memory.
- URL-based sources must become markdown before durable ingestion.
- Calendar support in v1 is internal planning, not external calendar integration.
- Cross-session continuity is required.

## Operating Mode

- Use the roadmap and phase artifacts to drive work.
- Update `STATE.md`, `SESSION-LOG.md`, and `HANDOFF.md` at the end of each substantive session.

## Framework Boundary

The `/intent` and `/project-init` framework is owned by `C:\Codex Documentation Home`.

Codex Brain should reference that framework for process guidance, but product-specific truth belongs in this folder.
