# File Documentation: indexer.md

## File Metadata
- **Path**: `docs/guides/agent/agent_component_reference/indexer.md`
- **Type**: Markdown Documentation
- **Size**: 871 bytes (0.85 KB)
- **Lines**: 29
- **Words**: 119
- **Characters**: 871
- **Last Modified**: 2025-11-19T02:13:23.787577
- **Extension**: `.md`

## Original Source

```markdown
---
sidebar_position: 40
slug: /indexer_component
---

# Indexer component

A component that defines how chunks are indexed.

---

An **Indexer** component indexes chunks and configures their storage formats in the document engine.

## Scenario

An **Indexer** component is the mandatory ending component for all ingestion pipelines.

## Configurations

### Search method

This setting configures how chunks are stored in the document engine: as full-text, embeddings, or both.

### Filename embedding weight

This setting defines the filename's contribution to the final embedding, which is a weighted combination of both the chunk content and the filename. Essentially, a higher value gives the filename more influence in the final *composite* embedding.

- 0.1: Filename contributes 10% (chunk content 90%)
- 0.5 (maximum): Filename contributes 50% (chunk content 90%)
```

## High-Level Overview

This is a Markdown Documentation located at `docs/guides/agent/agent_component_reference/indexer.md`.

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

- Potential test files: `docs/guides/agent/agent_component_reference/indexer.md`, `docs/guides/agent/agent_component_reference/indexer.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [indexer.md_kw.md](./indexer.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.248468*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
