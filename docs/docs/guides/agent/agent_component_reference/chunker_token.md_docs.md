# File Documentation: chunker_token.md

## File Metadata
- **Path**: `docs/guides/agent/agent_component_reference/chunker_token.md`
- **Type**: Markdown Documentation
- **Size**: 1,429 bytes (1.40 KB)
- **Lines**: 43
- **Words**: 193
- **Characters**: 1,429
- **Last Modified**: 2025-11-19T02:13:23.787577
- **Extension**: `.md`

## Original Source

```markdown
---
sidebar_position: 32
slug: /chunker_token_component
---

# Token chunker component

A component that splits texts into chunks, respecting a maximum token limit and using delimiters to find optimal breakpoints.

---

A **Token chunker** component is a text splitter that creates chunks by respecting a recommended maximum token length, using delimiters to ensure logical chunk breakpoints. It splits long texts into appropriately-sized, semantically related chunks.


## Scenario

A **Token chunker** component is optional, usually placed immediately after **Parser** or **Title chunker**.

## Configurations

### Recommended chunk size

The recommended maximum token limit for each created chunk. The **Token chunker** component creates chunks at specified delimiters. If this token limit is reached before a delimiter, a chunk is created at that point.

### Overlapped percent (%)

This defines the overlap percentage between chunks. An appropriate degree of overlap ensures semantic coherence without creating excessive, redundant tokens for the LLM.

- Default: 0
- Maximum: 30%


### Delimiters

Defaults to `\n`. Click the right-hand **Recycle bin** button to remove it, or click **+ Add** to add a delimiter.


### Output

The global variable name for the output of the **Token chunker** component, which can be referenced by subsequent components in the ingestion pipeline.

- Default: `chunks`
- Type: `Array<Object>`
```

## High-Level Overview

This is a Markdown Documentation located at `docs/guides/agent/agent_component_reference/chunker_token.md`.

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

- Potential test files: `docs/guides/agent/agent_component_reference/chunker_token.md`, `docs/guides/agent/agent_component_reference/chunker_token.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [chunker_token.md_kw.md](./chunker_token.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.242309*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
