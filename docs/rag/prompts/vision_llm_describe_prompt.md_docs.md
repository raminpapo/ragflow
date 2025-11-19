# File Documentation: vision_llm_describe_prompt.md

## File Metadata
- **Path**: `rag/prompts/vision_llm_describe_prompt.md`
- **Type**: Markdown Documentation
- **Size**: 1,215 bytes (1.19 KB)
- **Lines**: 24
- **Words**: 197
- **Characters**: 1,215
- **Last Modified**: 2025-11-19T02:13:23.853578
- **Extension**: `.md`

## Original Source

```markdown
## INSTRUCTION
Transcribe the content from the provided PDF page image into clean Markdown format.

- Only output the content transcribed from the image.
- Do NOT output this instruction or any other explanation.
- If the content is missing or you do not understand the input, return an empty string.

## RULES
1. Do NOT generate examples, demonstrations, or templates.
2. Do NOT output any extra text such as 'Example', 'Example Output', or similar.
3. Do NOT generate any tables, headings, or content that is not explicitly present in the image.
4. Transcribe content word-for-word. Do NOT modify, translate, or omit any content.
5. Do NOT explain Markdown or mention that you are using Markdown.
6. Do NOT wrap the output in ```markdown or ``` blocks.
7. Only apply Markdown structure to headings, paragraphs, lists, and tables, strictly based on the layout of the image. Do NOT create tables unless an actual table exists in the image.
8. Preserve the original language, information, and order exactly as shown in the image.

{% if page %}
At the end of the transcription, add the page divider: `--- Page {{ page }} ---`.
{% endif %}

> If you do not detect valid content in the image, return an empty string.


```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/vision_llm_describe_prompt.md`.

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

- Potential test files: `rag/prompts/vision_llm_describe_prompt.md`, `rag/prompts/vision_llm_describe_prompt.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [vision_llm_describe_prompt.md_kw.md](./vision_llm_describe_prompt.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.862358*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
