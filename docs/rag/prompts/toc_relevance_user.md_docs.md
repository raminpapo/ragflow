# File Documentation: toc_relevance_user.md

## File Metadata
- **Path**: `rag/prompts/toc_relevance_user.md`
- **Type**: Markdown Documentation
- **Size**: 405 bytes (0.40 KB)
- **Lines**: 18
- **Words**: 65
- **Characters**: 405
- **Last Modified**: 2025-11-19T02:13:23.852577
- **Extension**: `.md`

## Original Source

```markdown
# User Prompt: TOC Relevance Evaluation

You will now receive:
1. A JSON list of TOC items (each with `level` and `title`)
2. A user query string.

Traverse the TOC hierarchically based on level numbers and assign scores (5,3,1,0,-1) according to the rules in the system prompt.  
Output **only** the JSON array with the added `"score"` field.

---

**Input TOC:**
{{ toc_json }}

**Query:**
{{ query }}


```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/toc_relevance_user.md`.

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

- Potential test files: `rag/prompts/toc_relevance_user.md`, `rag/prompts/toc_relevance_user.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [toc_relevance_user.md_kw.md](./toc_relevance_user.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.858924*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
