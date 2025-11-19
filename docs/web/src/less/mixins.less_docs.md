# File Documentation: mixins.less

## File Metadata
- **Path**: `web/src/less/mixins.less`
- **Type**: Text File (.less)
- **Size**: 1,468 bytes (1.43 KB)
- **Lines**: 98
- **Words**: 161
- **Characters**: 1,468
- **Last Modified**: 2025-11-19T02:13:24.505585
- **Extension**: `.less`

## Original Source

```
.tableCell() {
  padding: 6px 13px;
  border: 1px solid #d1d9e0;
}

.chunkText() {
  em {
    color: var(--accent-primary);
    font-style: normal;
  }
  table {
    width: 100%;
    box-sizing: border-box;
    border-collapse: collapse;
  }

  caption {
    color: @blurBackground;
    font-size: 14px;
    height: 20px;
    line-height: 20px;
    font-weight: 600;
    margin-bottom: 6px;
  }

  th {
    // color: #fff;
    // background-color: @blurBackground;
    .tableCell;
  }

  td {
    .tableCell;
  }

  td:hover {
    background: @blurBackgroundHover;
  }

  tr:nth-child(even) {
    background-color: #f2f2f22a;
  }
}

.pointerCursor() {
  cursor: pointer;
}

.clearCardBody() {
  :global {
    .ant-card-body {
      padding: 0;
      margin: 0;
    }
  }
}

.textEllipsis() {
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.multipleLineEllipsis(@line) {
  display: -webkit-box;
  -webkit-box-orient: vertical;
  -webkit-line-clamp: @line;
  overflow: hidden;
  text-overflow: ellipsis;
}

.linkText() {
  border-radius: 6px;
  padding: 6px 10px;
  background-color: #eff8ff;
  border: 1px;
}

.commonNodeShadow() {
  box-shadow:
    -6px 0 12px 0 rgba(179, 177, 177, 0.08),
    -3px 0 6px -4px rgba(0, 0, 0, 0.12),
    -6px 0 16px 6px rgba(0, 0, 0, 0.05);
}

.commonNodeRadius() {
  border-radius: 10px;
}

.commonNode() {
  .commonNodeShadow();
  .commonNodeRadius();

  padding: 10px;
  background: white;
  width: 200px;
}

```

## High-Level Overview

This is a Text File (.less) located at `web/src/less/mixins.less`.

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

- Potential test files: `web/src/less/mixins.less`, `web/src/less/mixins.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [mixins.less_kw.md](./mixins.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.051976*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
