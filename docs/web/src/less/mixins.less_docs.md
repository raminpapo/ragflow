# Documentation: mixins.less

**Path**: `web/src/less/mixins.less`  
**Lines**: 98  
**Size**: 1468 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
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

## Overview

File with 98 lines and 1468 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/less/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mixins.less`, `mixins_test.less`