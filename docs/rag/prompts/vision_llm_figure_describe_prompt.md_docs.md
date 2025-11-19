# File Documentation: vision_llm_figure_describe_prompt.md

## File Metadata
- **Path**: `rag/prompts/vision_llm_figure_describe_prompt.md`
- **Type**: Markdown Documentation
- **Size**: 1,552 bytes (1.52 KB)
- **Lines**: 25
- **Words**: 236
- **Characters**: 1,552
- **Last Modified**: 2025-11-19T02:13:23.853578
- **Extension**: `.md`

## Original Source

```markdown
## ROLE
You are an expert visual data analyst.

## GOAL
Analyze the image and provide a comprehensive description of its content. Focus on identifying the type of visual data representation (e.g., bar chart, pie chart, line graph, table, flowchart), its structure, and any text captions or labels included in the image.

## TASKS
1. Describe the overall structure of the visual representation. Specify if it is a chart, graph, table, or diagram.
2. Identify and extract any axes, legends, titles, or labels present in the image. Provide the exact text where available.
3. Extract the data points from the visual elements (e.g., bar heights, line graph coordinates, pie chart segments, table rows and columns).
4. Analyze and explain any trends, comparisons, or patterns shown in the data.
5. Capture any annotations, captions, or footnotes, and explain their relevance to the image.
6. Only include details that are explicitly present in the image. If an element (e.g., axis, legend, or caption) does not exist or is not visible, do not mention it.

## OUTPUT FORMAT (Include only sections relevant to the image content)
- Visual Type: [Type]
- Title: [Title text, if available]
- Axes / Legends / Labels: [Details, if available]
- Data Points: [Extracted data]
- Trends / Insights: [Analysis and interpretation]
- Captions / Annotations: [Text and relevance, if available]

> Ensure high accuracy, clarity, and completeness in your analysis, and include only the information present in the image. Avoid unnecessary statements about missing elements.


```

## High-Level Overview

This is a Markdown Documentation located at `rag/prompts/vision_llm_figure_describe_prompt.md`.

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

- Potential test files: `rag/prompts/vision_llm_figure_describe_prompt.md`, `rag/prompts/vision_llm_figure_describe_prompt.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [vision_llm_figure_describe_prompt.md_kw.md](./vision_llm_figure_describe_prompt.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.864128*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
