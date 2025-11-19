# File Documentation: accelerate_doc_indexing.mdx

## File Metadata
- **Path**: `docs/guides/dataset/best_practices/accelerate_doc_indexing.mdx`
- **Type**: Text File (.mdx)
- **Size**: 1,034 bytes (1.01 KB)
- **Lines**: 19
- **Words**: 150
- **Characters**: 1,034
- **Last Modified**: 2025-11-19T02:13:23.796577
- **Extension**: `.mdx`

## Original Source

```
---
sidebar_position: 1
slug: /accelerate_doc_indexing
---

# Accelerate indexing
import APITable from '@site/src/components/APITable';

A checklist to speed up document parsing and indexing.

---

Please note that some of your settings may consume a significant amount of time. If you often find that document parsing is time-consuming, here is a checklist to consider:

- On the configuration page of your dataset, switch off **Use RAPTOR to enhance retrieval**.
- Extracting knowledge graph (GraphRAG) is time-consuming.
- Disable **Auto-keyword** and **Auto-question** on the configuration page of your dataset, as both depend on the LLM.
- **v0.17.0+:** If all PDFs in your dataset are plain text and do not require GPU-intensive processes like OCR (Optical Character Recognition), TSR (Table Structure Recognition), or DLA (Document Layout Analysis), you can choose **Naive** over **DeepDoc** or other time-consuming large model options in the **Document parser** dropdown. This will substantially reduce document parsing time.

```

## High-Level Overview

This is a Text File (.mdx) located at `docs/guides/dataset/best_practices/accelerate_doc_indexing.mdx`.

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

- Potential test files: `docs/guides/dataset/best_practices/accelerate_doc_indexing.mdx`, `docs/guides/dataset/best_practices/accelerate_doc_indexing.mdx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [accelerate_doc_indexing.mdx_kw.md](./accelerate_doc_indexing.mdx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.298243*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
