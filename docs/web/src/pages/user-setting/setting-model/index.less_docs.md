# Documentation: index.less

**Path**: `web/src/pages/user-setting/setting-model/index.less`  
**Lines**: 54  
**Size**: 1097 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```less
.modelContainer {
  width: 100%;
  .factoryOperationWrapper {
    text-align: right;
  }
  .llmList {
    padding-top: 10px;
  }
  .toBeAddedCard {
    border-radius: 24px;
    border: 1px solid #eaecf0;
    background: #e3f0ff;
    box-shadow: 0px 1px 2px 0px rgba(16, 24, 40, 0.05);
    :global(.ant-card-body) {
      padding: 10px 24px;
    }
    .addButton {
      padding: 0;
    }
  }
  .toBeAddedCardDark {
    border-radius: 24px;
    border: 1px solid #eaecf0;
    background: #e3f0ff2a;
    box-shadow: 0px 1px 2px 0px rgba(16, 24, 40, 0.05);
    :global(.ant-card-body) {
      padding: 10px 24px;
    }
    .addButton {
      padding: 0;
    }
  }
  .addedCard {
    border-radius: 18px;
    border: 1px solid #eaecf0;
    background: #e6e7eb;
    box-shadow: 0px 1px 2px 0px rgba(16, 24, 40, 0.05);
  }
  .addedCardDark {
    border-radius: 18px;
    border: 1px solid #eaecf0;
    background: #e6e7eb21;
    box-shadow: 0px 1px 2px 0px rgba(16, 24, 40, 0.05);
  }
  .modelDivider {
    margin: 0;
  }
  .modelTags {
    height: 40px;
    overflow: hidden;
    font-size: 8px;
  }
}

```

## Overview

File with 54 lines and 1097 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/user-setting/setting-model/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`