# Documentation: index.less

**Path**: `web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-card/index.less`  
**Lines**: 35  
**Size**: 434 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
.image {
  width: 100px !important;
  object-fit: contain;
}

.imagePreview {
  max-width: 50vw;
  max-height: 50vh;
  object-fit: contain;
}

.content {
  flex: 1;
  .chunkText;
}

.contentEllipsis {
  .multipleLineEllipsis(3);
}

.contentText {
  word-break: break-all !important;
}

.chunkCard {
  width: 100%;
}

.cardSelected {
  background-color: @selectedBackgroundColor;
}
.cardSelectedDark {
  background-color: #ffffff2f;
}

```

## Overview

File with 35 lines and 434 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-card/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.less`, `index_test.less`