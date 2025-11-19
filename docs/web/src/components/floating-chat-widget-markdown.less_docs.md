# Documentation: floating-chat-widget-markdown.less

**Path**: `web/src/components/floating-chat-widget-markdown.less`  
**Lines**: 58  
**Size**: 958 bytes  
**Type**: .less  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```less
/* floating-chat-widget-markdown.less */

.widget-citation-popover {
  max-width: 90vw;
  /* Use viewport width for better responsiveness */
  width: max-content;

  .ant-popover-inner {
    max-height: 400px;
    overflow-y: auto;
  }

  .ant-popover-inner-content {
    padding: 12px;
  }
}

/* Responsive breakpoints for popover width */
@media (min-width: 480px) {
  .widget-citation-popover {
    max-width: 360px;
  }
}

.widget-citation-content {

  p,
  div,
  span,
  button {
    word-break: break-word;
    overflow-wrap: break-word;
    white-space: normal;
  }
}

.floating-chat-widget {

  /* General styles for markdown content within the widget */
  p,
  div,
  ul,
  ol,
  blockquote {
    line-height: 1.6;
  }

  /* Enhanced image styles */
  img,
  .ant-image,
  .ant-image-img {
    max-width: 100% !important;
    height: auto !important;
    border-radius: 8px;
    margin: 8px 0 !important;
    display: inline-block !important;
  }
}
```

## Overview

File with 58 lines and 958 bytes.

## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_floating-chat-widget-markdown.less`, `floating-chat-widget-markdown_test.less`