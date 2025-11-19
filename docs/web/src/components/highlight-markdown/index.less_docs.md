# Documentation: index.less

**Path**: `web/src/components/highlight-markdown/index.less`  
**Lines**: 20  
**Size**: 382 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.text {
  .chunkText;
  font-size: 16px;
  li {
    padding: 4px 0px;
  }
  // p {
  //   white-space: pre-wrap; // https://stackoverflow.com/questions/60332183/new-line-with-react-markdown
  // }
}

.code {
  padding: 3px 6px 6px;
  margin: 0;
  white-space: break-spaces;
  background-color: rgba(129, 139, 152, 0.12);
  border-radius: 4px;
  color: var(--ant-color-text-base);
}

```

## Overview

File with 20 lines and 382 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/components/highlight-markdown/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`