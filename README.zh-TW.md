# Academic Research Skills for Codex

[![Version](https://img.shields.io/badge/version-v3.3.5-blue)](https://github.com/Imbad0202/academic-research-skills/releases/tag/v3.3.5)
[![License: CC BY-NC 4.0](https://img.shields.io/badge/license-CC%20BY--NC%204.0-lightgrey)](https://creativecommons.org/licenses/by-nc/4.0/)
[![Sponsor](https://img.shields.io/badge/sponsor-Buy%20Me%20a%20Coffee-orange?logo=buy-me-a-coffee)](https://buymeacoffee.com/crucify020v)

[English](README.md)

Academic Research Skills（ARS）是一套面向 Codex 的 repo-scoped skills，涵蓋學術研究、論文撰寫、同儕審查與研究到投稿的多階段工作流。

這個專案的核心原則是：AI 是協作者，不是替代者。ARS 的設計重點是降低重複勞務、暴露失敗模式，並保留人類在關鍵節點上的判斷。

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

- `AGENTS.md` 是這個 repo 的 Codex 入口文件。
- `.agents/skills/` 只放可被發現的 4 個 skills。
- `.agents/shared/` 放跨 skill 共用的 schema 與參考資料；它不是 skill。

## Skills

| Skill | 何時使用 | 主要輸出 |
|---|---|---|
| `deep-research` | 需要研究題目釐清、文獻回顧、事實查核、系統性回顧或引導式探索 | RQ brief、書目、綜述、研究報告 |
| `academic-paper` | 需要規劃、撰寫、修訂、格式轉換或 AI disclosure | 大綱、草稿、修訂包、格式化稿件 |
| `academic-paper-reviewer` | 需要結構化審查、複審、校準或引導式 critique | 審查報告、決策信、修訂路線圖 |
| `academic-pipeline` | 需要從研究到定稿的完整工作流 | 階段管理、誠信檢查、審查循環、最終定稿流程 |

完整 mode 清單請看 [MODE_REGISTRY.md](MODE_REGISTRY.md)。

## Quick Start

1. 在這個 repository root 開啟 Codex。
2. 讓 Codex 讀取 [AGENTS.md](AGENTS.md)。
3. 直接用對應 skill 的自然語言 prompt 開始工作。

範例：

- `引導我的研究：少子化對私立大學的影響`
- `幫我規劃一篇關於 AI 與高教品保的論文`
- `審查這篇稿件，並產出修訂路線圖`
- `幫我跑完整 academic pipeline`

簡短上手流程見 [QUICKSTART.md](QUICKSTART.md)。

## Shared Assets

跨 skill 共用的 schema、模式文件與驗證參考都放在 `.agents/shared/`。

常用入口：

- [`handoff_schemas.md`](.agents/shared/handoff_schemas.md)
- [`ground_truth_isolation_pattern.md`](.agents/shared/ground_truth_isolation_pattern.md)
- [`mode_spectrum.md`](.agents/shared/mode_spectrum.md)
- [`cross_model_verification.md`](.agents/shared/cross_model_verification.md)
- [`benchmark_report_pattern.md`](.agents/shared/benchmark_report_pattern.md)
- [`artifact_reproducibility_pattern.md`](.agents/shared/artifact_reproducibility_pattern.md)

## Cross-Model Verification

ARS 可以直接在 Codex 中使用，不需要額外模型設定。若要啟用跨模型驗證，可設定：

```bash
export ARS_CROSS_MODEL="gpt-5.4-pro"
export OPENAI_API_KEY="sk-your-key-here"
```

若要使用 Gemini，請參考 [`.agents/shared/cross_model_verification.md`](.agents/shared/cross_model_verification.md)。

## Validation

此 repo 內含 Python 驗證腳本，用於檢查：

- skill front matter 與 metadata
- spec consistency
- benchmark report schema
- reproducibility lock

這些腳本位於 `scripts/`，並由 `.github/workflows/spec-consistency.yml` 執行。

## Showcase

實際 pipeline 產出可見 [examples/showcase/](examples/showcase/)。

代表性檔案：

- [完稿論文（英文）](examples/showcase/full_paper_apa7.pdf)
- [完稿論文（中文）](examples/showcase/full_paper_zh_apa7.pdf)
- [Stage 2.5 誠信報告](examples/showcase/integrity_report_stage2.5.pdf)
- [Stage 4.5 誠信報告](examples/showcase/integrity_report_stage4.5.pdf)
- [第一輪同儕審查](examples/showcase/stage3_review_report.pdf)
- [複審報告](examples/showcase/stage3prime_rereview_report.pdf)

## Design Notes

- Human-in-the-loop 是硬設計，不是建議。
- 誠信檢查與審查循環是正式 workflow 階段。
- v1 刻意不使用 `.codex/agents/`；目前以 skills 搭配 shared support assets 為主。
