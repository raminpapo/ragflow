# File Documentation: set_metadata.md

## File Metadata
- **Path**: `docs/guides/dataset/set_metadata.md`
- **Type**: Markdown Documentation
- **Size**: 1,361 bytes (1.33 KB)
- **Lines**: 32
- **Words**: 204
- **Characters**: 1,361
- **Last Modified**: 2025-11-19T02:13:23.798577
- **Extension**: `.md`

## Original Source

```markdown
---
sidebar_position: -7
slug: /set_metadata
---

# Set metadata

Add metadata to an uploaded file

---

On the **Dataset** page of your dataset, you can add metadata to any uploaded file. This approach enables you to 'tag' additional information like URL, author, date, and more to an existing file. In an AI-powered chat, such information will be sent to the LLM with the retrieved chunks for content generation.

For example, if you have a dataset of HTML files and want the LLM to cite the source URL when responding to your query, add a `"url"` parameter to each file's metadata.

![Set metadata](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/set_metadata.jpg)

:::tip NOTE
Ensure that your metadata is in JSON format; otherwise, your updates will not be applied.
:::

![Input metadata](https://raw.githubusercontent.com/infiniflow/ragflow-docs/main/images/input_metadata.jpg)

## Related APIs

[Retrieve chunks](../../references/http_api_reference.md#retrieve-chunks)

## Frequently asked questions

### Can I set metadata for multiple documents at once?

No, you must set metadata *individually* for each document, as RAGFlow does not support batch setting of metadata. If you still consider this feature essential, please [raise an issue](https://github.com/infiniflow/ragflow/issues) explaining your use case and its importance.
```

## High-Level Overview

This is a Markdown Documentation located at `docs/guides/dataset/set_metadata.md`.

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

- Potential test files: `docs/guides/dataset/set_metadata.md`, `docs/guides/dataset/set_metadata.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [set_metadata.md_kw.md](./set_metadata.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.314435*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
