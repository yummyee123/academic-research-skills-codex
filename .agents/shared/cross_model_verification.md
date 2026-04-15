# Cross-Model Verification Protocol

## Overview

This protocol enables optional cross-model verification for high-stakes judgments. When enabled, a second model independently reviews selected outputs from the primary Codex session, reducing same-model blind spots.

**This is optional.** ARS works in a normal Codex session with no secondary verifier. Cross-model verification is an extra safety layer for integrity checks, devil's advocate challenges, and review judgments.

## Design Principles

- Keep Codex as the primary workspace runtime.
- Treat the verifier as an independent checker, not a tie-breaker that silently overrides the main result.
- Prevent anchoring: the verifier should see the source material, not the primary model's conclusion.
- Never block the pipeline solely because the secondary API is unavailable.

## Suggested Verifiers

| Model | API ID | Provider | Typical use |
|-------|--------|----------|-------------|
| GPT-5.4 Pro | `gpt-5.4-pro` | OpenAI | strongest reasoning, most expensive |
| GPT-5.4 | `gpt-5.4` | OpenAI | balanced verifier |
| Gemini 3.1 Pro | `gemini-3.1-pro-preview` | Google | factual cross-checking |

Recommended default: Codex session as primary + `gpt-5.4` or `gpt-5.4-pro` as verifier.

## Setup

### Prerequisites

You need an API key for at least one secondary provider. The primary ARS workflow still runs in Codex.

### Environment Variables

```bash
# Optional cross-model verifier
export ARS_CROSS_MODEL="gpt-5.4"
export OPENAI_API_KEY="sk-your-key-here"

# Or, for Gemini:
# export ARS_CROSS_MODEL="gemini-3.1-pro-preview"
# export GOOGLE_AI_API_KEY="AIza-your-key-here"
```

### Quick Check

In Codex, ask:

```text
Check if cross-model verification is available for ARS
```

The session should confirm whether `ARS_CROSS_MODEL` is set and whether the matching API key is present.

## How It Works

### Integrity Verification

When `ARS_CROSS_MODEL` is set:

- The primary integrity pass runs normally.
- After Phase A, a random sample of references is sent to the verifier independently.
- The verifier receives only the reference text and citation context.
- Disagreements are reported as `[CROSS-MODEL-DISAGREEMENT]` for human review.

Suggested sampling rule:

- Sample 30% of references.
- Minimum 5, maximum 15.
- If total references < 5, sample all references.

### Devil's Advocate

When `ARS_CROSS_MODEL` is set:

- After the primary devil's advocate report is drafted, the same material is sent to the verifier with a simplified critique prompt.
- Novel CRITICAL or MAJOR issues are added as `[CROSS-MODEL-FINDING]`.
- If the API call fails, log `[CROSS-MODEL-ERROR]` and continue with the single-model result.

### Peer Review

This remains optional and advisory. The verifier can be treated as a sixth, non-voting reviewer:

- scores stay separate
- major score divergence is flagged
- the original 5-reviewer consensus is not silently rewritten

## API Call Patterns

### OpenAI

```bash
curl -s https://api.openai.com/v1/chat/completions \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "'"$ARS_CROSS_MODEL"'",
    "messages": [
      {"role": "system", "content": "You are a verification assistant."},
      {"role": "user", "content": "'"$(echo "$PROMPT" | jq -Rs .)"'"}
    ],
    "temperature": 0.1,
    "max_tokens": 2000
  }' | jq -r '.choices[0].message.content'
```

### Google Gemini

```bash
curl -s "https://generativelanguage.googleapis.com/v1beta/models/${ARS_CROSS_MODEL}:generateContent?key=$GOOGLE_AI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "contents": [{"parts": [{"text": "'"$(echo "$PROMPT" | jq -Rs .)"'"}]}],
    "generationConfig": {"temperature": 0.1, "maxOutputTokens": 2000}
  }' | jq -r '.candidates[0].content.parts[0].text'
```

## Availability Check

Agents should check the environment at the start of the stage:

```bash
if [ -n "$ARS_CROSS_MODEL" ]; then
  case "$ARS_CROSS_MODEL" in
    gpt-5.4*)
      [ -n "$OPENAI_API_KEY" ] && echo "CROSS_MODEL_AVAILABLE=openai" \
        || echo "WARNING: OPENAI_API_KEY is missing" ;;
    gemini*)
      [ -n "$GOOGLE_AI_API_KEY" ] && echo "CROSS_MODEL_AVAILABLE=google" \
        || echo "WARNING: GOOGLE_AI_API_KEY is missing" ;;
    *)
      echo "WARNING: unsupported ARS_CROSS_MODEL=$ARS_CROSS_MODEL"
      echo "CROSS_MODEL_AVAILABLE=none" ;;
  esac
else
  echo "CROSS_MODEL_AVAILABLE=none"
fi
```

If the model name is unsupported or the API key is missing, the agent should warn once and continue in single-model mode.

## Cost and Latency

- Integrity verification typically adds a handful of verifier API calls.
- Devil's advocate cross-checking usually adds one call per checkpoint.
- Latency increases by seconds to low minutes depending on paper length and batching.
- Cost scales with prompt length and verifier choice.

## Limitations

1. Cross-model verification reduces some blind spots but does not eliminate frame-lock.
2. Different models return different response shapes; keep prompts simple and structured.
3. A verifier disagreement is a review signal, not proof that the primary output is wrong.
4. This protocol should strengthen human review, not replace it.

## Graceful Degradation

If cross-model verification fails:

- log `[CROSS-MODEL-ERROR: reason]`
- continue with the primary result
- note in the report that the run completed in single-model mode
