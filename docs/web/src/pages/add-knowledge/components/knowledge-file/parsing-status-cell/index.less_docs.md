# Documentation: index.less

**Path**: `web/src/pages/add-knowledge/components/knowledge-file/parsing-status-cell/index.less`  
**Lines**: 37  
**Size**: 529 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.popoverContent {
  width: 40vw;

  .popoverContentItem {
    display: flex;
    gap: 10px;
  }

  .popoverContentText {
    white-space: pre-line;
    max-height: 50vh;
    overflow: auto;
    .popoverContentErrorLabel {
      color: red;
    }
  }
}

.operationIcon {
  text-align: center;
  display: flex;
  &:hover {
    cursor: pointer;
  }
}
.operationIconSpin {
  animation: spin 1s linear infinite;
  @keyframes spin {
    0% {
      transform: rotate(0deg);
    }
    100% {
      transform: rotate(360deg);
    }
  }
}

```

## Overview

File with 37 lines and 529 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/add-knowledge/components/knowledge-file/parsing-status-cell/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`