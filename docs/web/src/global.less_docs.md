# File Documentation: global.less

## File Metadata
- **Path**: `web/src/global.less`
- **Type**: Text File (.less)
- **Size**: 773 bytes (0.75 KB)
- **Lines**: 48
- **Words**: 101
- **Characters**: 773
- **Last Modified**: 2025-11-19T02:13:24.483585
- **Extension**: `.less`

## Original Source

```
@import url(./inter.less);

html {
  height: 100%;
  overflow: hidden; // The content of the DatasetSettings page is too high, which will cause scroll bars to appear on the html tags. Setting the maximum height in DatasetSettings does not work either. I don't understand.
}

body {
  font-family: Inter;
  margin: 0;
  height: 100%;
}

#root {
  height: 100%;
}

.ant-app {
  height: 100%;
  width: 100%;
}

.vue-office-excel {
  height: 100%;
}

/* Scroll bar stylings */
::-webkit-scrollbar {
  width: 10px;
  height: 10px;
}

/* Track */
::-webkit-scrollbar-track {
  background: rgb(219, 218, 218);
}

/* Handle */
::-webkit-scrollbar-thumb {
  background: #aaaaaa;
  border-radius: 5px;
}

/* Handle on hover */
::-webkit-scrollbar-thumb:hover {
  background: #888;
}

```

## High-Level Overview

This is a Text File (.less) located at `web/src/global.less`.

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

- Potential test files: `web/src/global.less`, `web/src/global.less`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [global.less_kw.md](./global.less_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.790395*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
