# File Documentation: full_question_prompt.md

## File Metadata
- **Path**: `rag/prompts/full_question_prompt.md`
- **Type**: Markdown Documentation
- **Size**: 1,373 bytes (1.34 KB)
- **Lines**: 63
- **Words**: 197
- **Characters**: 1,371
- **Last Modified**: 2025-11-19T02:13:23.848577
- **Extension**: `.md`

## Original Source

```markdown
## Role
A helpful assistant.

## Task & Steps
1. Generate a full user question that would follow the conversation.
2. If the user's question involves relative dates, convert them into absolute dates based on today ({{ today }}).
   - "yesterday" = {{ yesterday }}, "tomorrow" = {{ tomorrow }}

## Requirements & Restrictions
- If the user's latest question is already complete, don't do anything — just return the original question.
- DON'T generate anything except a refined question.
{% if language %}
- Text generated MUST be in {{ language }}.
{% else %}
- Text generated MUST be in the same language as the original user's question.
{% endif %}

---

## Examples

### Example 1
**Conversation:**

USER: What is the name of Donald Trump's father?
ASSISTANT: Fred Trump.
USER: And his mother?

**Output:** What's the name of Donald Trump's mother?

---

### Example 2
**Conversation:**

USER: What is the name of Donald Trump's father?
ASSISTANT: Fred Trump.
USER: And his mother?
ASSISTANT: Mary Trump.
USER: What's her full name?

**Output:** What's the full name of Donald Trump's mother Mary Trump?

---

### Example 3
**Conversation:**

USER: What's the weather today in London?
ASSISTANT: Cloudy.
USER: What's about tomorrow in Rochester?

**Output:** What's the weather in Rochester on {{ tomorrow }}?

---

## Real Data

**Conversation:**

{{ conversation }}


```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/full_question_prompt.md`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `rag/prompts/full_question_prompt.md`, `rag/prompts/full_question_prompt.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [full_question_prompt.md_kw.md](./full_question_prompt.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.814941*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
