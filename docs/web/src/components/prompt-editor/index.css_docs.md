# File Documentation: index.css

## File Metadata
- **Path**: `web/src/components/prompt-editor/index.css`
- **Type**: CSS Stylesheet
- **Size**: 1,294 bytes (1.26 KB)
- **Lines**: 77
- **Words**: 171
- **Characters**: 1,294
- **Last Modified**: 2025-11-19T02:13:24.457584
- **Extension**: `.css`

## Original Source

```css
.typeahead-popover {
  background: #fff;
  box-shadow: 0px 5px 10px rgba(0, 0, 0, 0.3);
  border-radius: 8px;
  position: fixed;
  z-index: 1000;
}

.typeahead-popover ul {
  list-style: none;
  margin: 0;
  max-height: 200px;
  overflow-y: scroll;
}

.typeahead-popover ul::-webkit-scrollbar {
  display: none;
}

.typeahead-popover ul {
  -ms-overflow-style: none;
  scrollbar-width: none;
}

.typeahead-popover ul li {
  margin: 0;
  min-width: 180px;
  font-size: 14px;
  outline: none;
  cursor: pointer;
  border-radius: 8px;
}

.typeahead-popover ul li.selected {
  background: #eee;
}

.typeahead-popover li {
  margin: 0 8px 0 8px;
  color: #050505;
  cursor: pointer;
  line-height: 16px;
  font-size: 15px;
  display: flex;
  align-content: center;
  flex-direction: row;
  flex-shrink: 0;
  background-color: #fff;
  border: 0;
}

.typeahead-popover li.active {
  display: flex;
  width: 20px;
  height: 20px;
  background-size: contain;
}

.typeahead-popover li .text {
  display: flex;
  line-height: 20px;
  flex-grow: 1;
  min-width: 150px;
}

.typeahead-popover li .icon {
  display: flex;
  width: 20px;
  height: 20px;
  user-select: none;
  margin-right: 8px;
  line-height: 16px;
  background-size: contain;
  background-repeat: no-repeat;
  background-position: center;
}

```

## High-Level Overview

This is a CSS Stylesheet located at `web/src/components/prompt-editor/index.css`.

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

- Potential test files: `web/src/components/prompt-editor/index.css`, `web/src/components/prompt-editor/index.css`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

0 keywords identified. See [index.css_kw.md](./index.css_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.445094*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
