# File Documentation: switch_doc_engine.md

## File Metadata
- **Path**: `docs/develop/switch_doc_engine.md`
- **Type**: Markdown Documentation
- **Size**: 770 bytes (0.75 KB)
- **Lines**: 34
- **Words**: 105
- **Characters**: 770
- **Last Modified**: 2025-11-19T02:13:23.783577
- **Extension**: `.md`

## Original Source

```markdown
---
sidebar_position: 3
slug: /switch_doc_engine
---

# Switch document engine

Switch your doc engine from Elasticsearch to Infinity.

---

RAGFlow uses Elasticsearch by default for storing full text and vectors. To switch to [Infinity](https://github.com/infiniflow/infinity/), follow these steps:

:::caution WARNING
Switching to Infinity on a Linux/arm64 machine is not yet officially supported.
:::

1. Stop all running containers:

   ```bash
   $ docker compose -f docker/docker-compose.yml down -v
   ```

:::caution WARNING
`-v` will delete the docker container volumes, and the existing data will be cleared.
:::

2. Set `DOC_ENGINE` in **docker/.env** to `infinity`.

3. Start the containers:

   ```bash
   $ docker compose -f docker-compose.yml up -d
   ```
```

## High-Level Overview

This is a Markdown Documentation located at `docs/develop/switch_doc_engine.md`.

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

- Potential test files: `docs/develop/switch_doc_engine.md`, `docs/develop/switch_doc_engine.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [switch_doc_engine.md_kw.md](./switch_doc_engine.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.218513*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
