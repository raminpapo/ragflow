# File Documentation: extract_table_of_contents.md

## File Metadata
- **Path**: `docs/guides/dataset/extract_table_of_contents.md`
- **Type**: Markdown Documentation
- **Size**: 1,723 bytes (1.68 KB)
- **Lines**: 39
- **Words**: 244
- **Characters**: 1,723
- **Last Modified**: 2025-11-19T02:13:23.798577
- **Extension**: `.md`

## Original Source

```markdown
---
sidebar_position: 4
slug: /enable_table_of_contents
---

# Extract table of contents

Extract table of contents (TOC) from documents to provide long context RAG and improve retrieval.

---

During indexing, this technique uses LLM to extract and generate chapter information, which is added to each chunk to provide sufficient global context. At the retrieval stage, it first uses the chunks matched by search, then supplements missing chunks based on the table of contents structure. This addresses issues caused by chunk fragmentation and insufficient context, improving answer quality.

:::danger WARNING
Enabling TOC extraction requires significant memory, computational resources, and tokens.
:::

## Prerequisites

The system's default chat model is used to summarize clustered content. Before proceeding, ensure that you have a chat model properly configured:

![Set default models](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/set_default_models.jpg)

## Quickstart

1. Navigate to the **Configuration** page.

2. Enable **TOC Enhance**.

3. To use this technique during retrieval, do either of the following:
   
   - In the **Chat setting** panel of your chat app, switch on the **TOC Enhance** toggle.
   - If you are using an agent, click the **Retrieval** agent component to specify the dataset(s) and switch on the **TOC Enhance** toggle.

## Frequently asked questions

### Will previously parsed files be searched using the TOC enhancement feature once I enable `TOC Enhance`?

No. Only files parsed after you enable **TOC Enhance** will be searched using the TOC enhancement feature. To apply this feature to files parsed before enabling **TOC Enhance**, you must reparse them.
```

## High-Level Overview

This is a Markdown Documentation located at `docs/guides/dataset/extract_table_of_contents.md`.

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

- Potential test files: `docs/guides/dataset/extract_table_of_contents.md`, `docs/guides/dataset/extract_table_of_contents.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [extract_table_of_contents.md_kw.md](./extract_table_of_contents.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.308096*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
