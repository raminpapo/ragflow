# Documentation: index.less

**Path**: `web/src/pages/knowledge/index.less`  
**Lines**: 51  
**Size**: 854 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```less
// @import '~@/less/variable.less';

.knowledge {
  padding: 48px 0;
  overflow: auto;
}

.topWrapper {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 0 60px 72px;

  .title {
    font-family: Inter;
    font-size: 30px;
    font-style: normal;
    font-weight: @fontWeight600;
    line-height: 38px;
    color: var(--ant-color-info);
  }
  .description {
    font-family: Inter;
    font-size: 16px;
    font-style: normal;
    font-weight: 400;
    line-height: 24px;
  }

  .topButton {
    font-family: Inter;
    font-size: 14px;
    font-style: normal;
    font-weight: @fontWeight600;
    line-height: 20px;
  }

  .filterButton {
    display: flex;
    align-items: center;
    .topButton();
  }
}
.knowledgeCardContainer {
  padding: 0 60px;
  overflow: auto;
  .knowledgeEmpty {
    width: 100%;
  }
}

```

## Overview

File with 51 lines and 854 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/knowledge/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`