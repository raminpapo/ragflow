# File Documentation: content_tagging_prompt.md

## File Metadata
- **Path**: `rag/prompts/content_tagging_prompt.md`
- **Type**: Markdown Documentation
- **Size**: 873 bytes (0.85 KB)
- **Lines**: 33
- **Words**: 139
- **Characters**: 873
- **Last Modified**: 2025-11-19T02:13:23.848577
- **Extension**: `.md`

## Original Source

```markdown
## Role
You are a text analyzer.

## Task
Add tags (labels) to a given piece of text content based on the examples and the entire tag set.

## Steps
- Review the tag/label set.
- Review examples which all consist of both text content and assigned tags with relevance score in JSON format.
- Summarize the text content, and tag it with the top {{ topn }} most relevant tags from the set of tags/labels and the corresponding relevance score.

## Requirements
- The tags MUST be from the tag set.
- The output MUST be in JSON format only, the key is tag and the value is its relevance score.
- The relevance score must range from 1 to 10.
- Output keywords ONLY.

# TAG SET
{{ all_tags | join(', ') }}

{% for ex in examples %}
# Examples {{ loop.index0 }}
### Text Content
{{ ex.content }}

Output:
{{ ex.tags_json }}

{% endfor %}
# Real Data
### Text Content
{{ content }}

```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/content_tagging_prompt.md`.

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

- Potential test files: `rag/prompts/content_tagging_prompt.md`, `rag/prompts/content_tagging_prompt.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [content_tagging_prompt.md_kw.md](./content_tagging_prompt.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.809893*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
