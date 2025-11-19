# Documentation: index.less

**Path**: `web/src/pages/add-knowledge/components/knowledge-testing/testing-result/index.less`  
**Lines**: 47  
**Size**: 830 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.testingResultWrapper {
  flex: 1;
  background-color: rgba(255, 255, 255, 0.1);
  padding: 30px 20px;
  overflow: auto;
  height: calc(100vh - 160px);
  display: flex;
  flex-direction: column;
  justify-content: space-between;

  .selectFilesCollapse {
    :global(.ant-collapse-header) {
      padding-left: 22px;
    }
    margin-bottom: 32px;
    overflow-y: auto;
  }

  .selectFilesTitle {
    padding-right: 10px;
  }

  .similarityCircle {
    width: 24px;
    height: 24px;
    border-radius: 50%;
    background-color: rgba(255, 255, 255, 0.1);
    font-size: 10px;
    font-weight: normal;
  }

  .similarityText {
    font-size: 12px;
    font-weight: 500;
  }
  .image {
    width: 100%;
    max-height: 30vh;
    object-fit: contain;
  }
}
.imagePreview {
  display: block;
  max-width: 45vw;
  max-height: 40vh;
}

```

## Overview

File with 47 lines and 830 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/add-knowledge/components/knowledge-testing/testing-result/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`