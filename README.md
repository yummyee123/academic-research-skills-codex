# Academic Research Skills for Codex

[![Version](https://img.shields.io/badge/version-v3.3.5-blue)](https://github.com/Imbad0202/academic-research-skills/releases/tag/v3.3.5)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/license-CC%20BY--NC%204.0-lightgrey)](https://creativecommons.org/licenses/by-nc/4.0/)
[![Sponsor](https://img.shields.io/badge/sponsor-Buy%20Me%20a%20Coffee-orange?logo=buy-me-a-coffee)](https://buymeacoffee.com/crucify020v)

[Traditional Chinese](README.zh-TW.md)

Academic Research Skills (ARS) is a Codex-native suite of repo-scoped skills for academic research, paper writing, peer review, and multi-stage research-to-publication workflows.

AI is a copilot here, not the pilot. ARS is designed to reduce grunt work, surface failure modes, and keep human judgment in the loop.

## Repository Layout

```text
AGENTS.md
.agents/
  skills/
    deep-research/
    academic-paper/
    academic-paper-reviewer/
    academic-pipeline/
  shared/
README.md
README.zh-TW.md
QUICKSTART.md
MODE_REGISTRY.md
```

- `AGENTS.md` is the repo-wide Codex entrypoint.
- `.agents/skills/` contains the 4 discoverable skills.
- `.agents/shared/` contains cross-skill schemas and reference material. It is support content, not a skill.

## Skills

| Skill | Use it when you need | Core outputs |
|---|---|---|
| `deep-research` | research scoping, literature review, fact-checking, systematic review, or guided exploration | RQ brief, bibliography, synthesis, research report |
| `academic-paper` | paper planning, drafting, revising, formatting, or disclosure generation | outline, draft, revision package, formatted manuscript |
| `academic-paper-reviewer` | structured peer review, re-review, calibration, or guided critique | review reports, decision letters, revision roadmaps |
| `academic-pipeline` | an orchestrated workflow from research to final paper | stage tracking, integrity gates, review loops, finalization flow |

See [MODE_REGISTRY.md](MODE_REGISTRY.md) for the full mode inventory.

## Quick Start

1. Open Codex at this repository root.
2. Let Codex load [AGENTS.md](AGENTS.md).
3. Use prompts that match the skill you need.

Examples:

- `Guide my research on the impact of declining birth rates on private universities`
- `Help me plan a paper on AI and higher education quality assurance`
- `Review this manuscript and give me a revision roadmap`
- `Run the full academic pipeline for this topic`

See [QUICKSTART.md](QUICKSTART.md) for a shorter walkthrough.

## Shared Assets

Cross-skill schemas, shared patterns, and validation references live under `.agents/shared/`.

Useful starting points:

- [`handoff_schemas.md`](.agents/shared/handoff_schemas.md)
- [`ground_truth_isolation_pattern.md`](.agents/shared/ground_truth_isolation_pattern.md)
- [`mode_spectrum.md`](.agents/shared/mode_spectrum.md)
- [`cross_model_verification.md`](.agents/shared/cross_model_verification.md)
- [`benchmark_report_pattern.md`](.agents/shared/benchmark_report_pattern.md)
- [`artifact_reproducibility_pattern.md`](.agents/shared/artifact_reproducibility_pattern.md)

## Cross-Model Verification

ARS can run in Codex without any extra model configuration. Optional cross-model verification can be enabled by setting:

```bash
export ARS_CROSS_MODEL="gpt-5.4-pro"
export OPENAI_API_KEY="sk-your-key-here"
```

Google Gemini can also be configured; see [`.agents/shared/cross_model_verification.md`](.agents/shared/cross_model_verification.md).

## Validation

The repository includes Python validation scripts for:

- skill front matter and metadata
- spec consistency
- benchmark report schema checks
- reproducibility lock checks

These scripts live in `scripts/` and are wired into `.github/workflows/spec-consistency.yml`.

## Showcase

Real pipeline artifacts are available under [examples/showcase/](examples/showcase/).

Notable files:

- [Final Paper (EN)](examples/showcase/full_paper_apa7.pdf)
- [Final Paper (ZH)](examples/showcase/full_paper_zh_apa7.pdf)
- [Integrity Report Stage 2.5](examples/showcase/integrity_report_stage2.5.pdf)
- [Integrity Report Stage 4.5](examples/showcase/integrity_report_stage4.5.pdf)
- [Peer Review Round 1](examples/showcase/stage3_review_report.pdf)
- [Re-Review](examples/showcase/stage3prime_rereview_report.pdf)

## Design Notes

- Human-in-the-loop is mandatory by design.
- Integrity checks and review loops are first-class workflow stages.
- `.codex/agents/` is intentionally not used in v1; the repo relies on skills plus shared support material.
