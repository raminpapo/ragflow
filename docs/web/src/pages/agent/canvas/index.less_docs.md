# Documentation: index.less

**Path**: `web/src/pages/agent/canvas/index.less`  
**Lines**: 12  
**Size**: 230 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.canvasWrapper {
  position: relative;
  height: calc(100% - 64px);
  :global(.react-flow__node-group) {
    .commonNode();
    border-radius: 0 0 10px 10px;
    padding: 0;
    border: 0;
    background-color: transparent;
  }
}

```

## Overview

File with 12 lines and 230 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/agent/canvas/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`