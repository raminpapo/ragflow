# Documentation: index.less

**Path**: `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/index.less`  
**Lines**: 30  
**Size**: 508 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.testingControlWrapper {
  width: 350px;
  background-color: rgba(255, 255, 255, 0.1);
  padding: 30px 20px;
  overflow: auto;
  height: calc(100vh - 160px);

  .historyTitle {
    padding: 30px 0 20px;
  }
  .historyIcon {
    vertical-align: middle;
  }
  .historyCardWrapper {
    width: 100%;
  }
  .historyCard {
    width: 100%;
    :global(.ant-card-body) {
      padding: 10px;
    }
  }
  .historyText {
    overflow: hidden;
    text-overflow: ellipsis;
    white-space: nowrap;
    flex: 1;
  }
}

```

## Overview

File with 30 lines and 508 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/add-knowledge/components/knowledge-testing/testing-control/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`