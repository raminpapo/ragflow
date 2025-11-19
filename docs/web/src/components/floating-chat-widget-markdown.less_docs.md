# File Documentation: floating-chat-widget-markdown.less

## File Metadata
- **Path**: `web/src/components/floating-chat-widget-markdown.less`
- **Type**: Text File (.less)
- **Size**: 958 bytes (0.94 KB)
- **Lines**: 58
- **Words**: 115
- **Characters**: 958
- **Last Modified**: 2025-11-19T02:13:24.410584
- **Extension**: `.less`

## Original Source

```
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

## High-Level Overview

This is a Text File (.less) located at `web/src/components/floating-chat-widget-markdown.less`.

## Structure Analysis

Structure analysis not available for this file type.

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `web/src/components/floating-chat-widget-markdown.less`, `web/src/components/floating-chat-widget-markdown.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [floating-chat-widget-markdown.less_kw.md](./floating-chat-widget-markdown.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.044665*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
