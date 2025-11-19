# File Documentation: chunker_title.md

## File Metadata
- **Path**: `docs/guides/agent/agent_component_reference/chunker_title.md`
- **Type**: Markdown Documentation
- **Size**: 1,072 bytes (1.05 KB)
- **Lines**: 40
- **Words**: 144
- **Characters**: 1,072
- **Last Modified**: 2025-11-19T02:13:23.787577
- **Extension**: `.md`

## Original Source

```markdown
---
sidebar_position: 31
slug: /chunker_title_component
---

# Title chunker component

A component that splits texts into chunks by heading level.

---

A **Token chunker** component is a text splitter that uses specified heading level as delimiter to define chunk boundaries and create chunks.

## Scenario

A **Title chunker** component is optional, usually placed immediately after **Parser**.

:::caution WARNING
Placing a **Title chunker** after a **Token chunker** is invalid and will cause an error. Please note that this restriction is not currently system-enforced and requires your attention.
:::

## Configurations

### Hierarchy

Specifies the heading level to define chunk boundaries: 

- H1
- H2
- H3 (Default)
- H4

Click **+ Add** to add heading levels here or update the corresponding **Regular Expressions** fields for custom heading patterns.

### Output

The global variable name for the output of the **Title chunker** component, which can be referenced by subsequent components in the ingestion pipeline.

- Default: `chunks`
- Type: `Array<Object>`
```

## High-Level Overview

This is a Markdown Documentation located at `docs/guides/agent/agent_component_reference/chunker_title.md`.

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

- Potential test files: `docs/guides/agent/agent_component_reference/chunker_title.md`, `docs/guides/agent/agent_component_reference/chunker_title.md`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [chunker_title.md_kw.md](./chunker_title.md_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:08.240476*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
