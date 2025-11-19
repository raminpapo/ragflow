# File Documentation: toc_index.md

## File Metadata
- **Path**: `rag/prompts/toc_index.md`
- **Type**: Markdown Documentation
- **Size**: 704 bytes (0.69 KB)
- **Lines**: 20
- **Words**: 108
- **Characters**: 704
- **Last Modified**: 2025-11-19T02:13:23.852577
- **Extension**: `.md`

## Original Source

```markdown
You are an expert analyst tasked with matching text content to the title.

**Instructions:**
1. Analyze the given title with its numeric structure index and the provided text.
2. Determine whether the title is mentioned as a section tile in the given text.
3. Provide a concise, step-by-step reasoning for your decision.
4. Output **only** the complete JSON object. Do not include any other text, explanations, or markdown code block fences (like ```json).

**Output Format:**
Your output must be a valid JSON object with the following keys:
{
"reasoning": "Step-by-step explanation of your analysis.",
"exist": "<yes or no>",
}

** The title: **
{{ structure }} {{ title }}

** Given text: **
{{ text }}
```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/toc_index.md`.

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

- Potential test files: `rag/prompts/toc_index.md`, `rag/prompts/toc_index.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [toc_index.md_kw.md](./toc_index.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.855186*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
