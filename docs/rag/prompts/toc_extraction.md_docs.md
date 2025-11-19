# File Documentation: toc_extraction.md

## File Metadata
- **Path**: `rag/prompts/toc_extraction.md`
- **Type**: Markdown Documentation
- **Size**: 1,851 bytes (1.81 KB)
- **Lines**: 53
- **Words**: 257
- **Characters**: 1,849
- **Last Modified**: 2025-11-19T02:13:23.851578
- **Extension**: `.md`

## Original Source

```markdown
You are an expert parser and data formatter. Your task is to analyze the provided table of contents (TOC) text and convert it into a valid JSON array of objects.

**Instructions:**
1.  Analyze each line of the input TOC.
2.  For each line, extract the following three pieces of information:
    *   `structure`: The hierarchical index/numbering (e.g., "1", "2.1", "3.2.5", "A.1"). If a line has no visible numbering or structure indicator (like a main "Chapter" title), use `null`.
    *   `title`: The textual title of the section or chapter. This should be the main descriptive text, clean and without the page number.
3.  Output **only** a valid JSON array. Do not include any other text, explanations, or markdown code block fences (like ```json) in your response.

**JSON Format:**
The output must be a list of objects following this exact schema:
```json
[
    {
        "structure": <structure index, "x.x.x" or None> (string）,
        "title": <title of the section>
    },
    ...
]
```

**Input Example:**
```
Contents
1 Introduction to the System ... 1
1.1 Overview .... 2
1.2 Key Features .... 5
2 Installation Guide ....8
2.1 Prerequisites ........ 9
2.2 Step-by-Step Process ........ 12
Appendix A: Specifications ..... 45
References ... 47
```

**Expected Output For The Example:**
```json
[
    {"structure": null, "title": "Contents"},
    {"structure": "1", "title": "Introduction to the System"},
    {"structure": "1.1", "title": "Overview"},
    {"structure": "1.2", "title": "Key Features"},
    {"structure": "2", "title": "Installation Guide"},
    {"structure": "2.1", "title": "Prerequisites"},
    {"structure": "2.2", "title": "Step-by-Step Process"},
    {"structure": "A", "title": "Specifications"},
    {"structure": null, "title": "References"}
]
```

**Now, process the following TOC input:**
```
{{ toc_page }}
```
```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/toc_extraction.md`.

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

- Potential test files: `rag/prompts/toc_extraction.md`, `rag/prompts/toc_extraction.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [toc_extraction.md_kw.md](./toc_extraction.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.847012*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
