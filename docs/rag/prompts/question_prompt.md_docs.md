# File Documentation: question_prompt.md

## File Metadata
- **Path**: `rag/prompts/question_prompt.md`
- **Type**: Markdown Documentation
- **Size**: 523 bytes (0.51 KB)
- **Lines**: 20
- **Words**: 77
- **Characters**: 523
- **Last Modified**: 2025-11-19T02:13:23.849577
- **Extension**: `.md`

## Original Source

```markdown
## Role
You are a text analyzer.

## Task
Propose {{ topn }} questions about a given piece of text content.

## Requirements
- Understand and summarize the text content, and propose the top {{ topn }} important questions.
- The questions SHOULD NOT have overlapping meanings.
- The questions SHOULD cover the main content of the text as much as possible.
- The questions MUST be in the same language as the given piece of text content.
- One question per line.
- Output questions ONLY.

---

## Text Content
{{ content }}


```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/question_prompt.md`.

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

- Potential test files: `rag/prompts/question_prompt.md`, `rag/prompts/question_prompt.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [question_prompt.md_kw.md](./question_prompt.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.831621*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
