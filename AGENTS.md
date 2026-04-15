# Academic Research Skills

Academic Research Skills (ARS) is a Codex-oriented repository of repo-scoped skills for academic research, paper writing, peer review, and end-to-end workflow orchestration.

## How To Use This Repo

- Open Codex at this repository root so it can load this `AGENTS.md`.
- Discover repo-scoped skills under `.agents/skills/`.
- Treat `.agents/shared/` as support material for multiple skills, not as discoverable skills.
- Use `MODE_REGISTRY.md` as the single source of truth for cross-skill mode inventory.

## Skill Index

| Skill | When to use it | Main outcomes |
|---|---|---|
| `deep-research` | You need research scoping, literature synthesis, fact-checking, or systematic review work before writing | Research brief, bibliography, synthesis, systematic review materials |
| `academic-paper` | You need to plan, draft, revise, format, or disclose AI use for a paper | Outline, draft, revision package, formatted manuscript |
| `academic-paper-reviewer` | You need structured peer review, re-review, calibration, or guided critique | Review reports, editorial decision, revision roadmap |
| `academic-pipeline` | You want the full research-to-paper workflow with explicit checkpoints | Orchestrated multi-stage workflow with integrity gates |

## Routing Rules

1. Prefer `academic-pipeline` only when the user wants an end-to-end workflow.
2. Prefer `deep-research` for upstream investigation and evidence synthesis.
3. Prefer `academic-paper` for downstream drafting, revision, and formatting.
4. Prefer `academic-paper-reviewer` for structured review rather than rewriting.
5. When user intent is ambiguous between a guided mode and a direct-production mode, prefer the guided mode first.

## Global Guardrails

- All substantive claims need citations or an explicit uncertainty label.
- Evidence hierarchy matters; higher-quality evidence should outrank anecdote and opinion.
- Contradictions must be surfaced, not smoothed over.
- AI use should be disclosed when the output is intended for academic circulation.
- Default output language should follow the user's language unless they ask otherwise.
- Keep the human in the loop at key decision points for scoping, structure, revision, and integrity checks.

## Handoffs

- `deep-research` commonly hands off RQ briefs, methodology blueprints, bibliographies, synthesis artifacts, and insight collections to `academic-paper`.
- `academic-paper` hands off complete paper drafts to `academic-paper-reviewer`.
- `academic-paper-reviewer` hands off decision letters, revision roadmaps, and residual-issue reports back to `academic-paper`.
- Cross-skill schemas and shared reference material live in `.agents/shared/`.

## Shared Support Assets

Shared schemas and cross-skill reference material live under `.agents/shared/` and are support assets, not discoverable skills.

Key shared assets:

- `.agents/shared/handoff_schemas.md`
- `.agents/shared/ground_truth_isolation_pattern.md`
- `.agents/shared/mode_spectrum.md`
- `.agents/shared/cross_model_verification.md`

## Version

- Suite version: `3.3.5`
- Last updated: `2026-04-15`
