# File Documentation: resize-icon.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/resize-icon.tsx`
- **Type**: TypeScript React Component
- **Size**: 744 bytes (0.73 KB)
- **Lines**: 33
- **Words**: 93
- **Characters**: 744
- **Last Modified**: 2025-11-19T02:13:24.574586
- **Extension**: `.tsx`

## Original Source

```tsx
export function ResizeIcon() {
  return (
    <svg
      xmlns="http://www.w3.org/2000/svg"
      width="14"
      height="14"
      viewBox="0 0 24 24"
      strokeWidth="2"
      stroke="var(--text-disabled)"
      fill="none"
      strokeLinecap="round"
      strokeLinejoin="round"
      style={{
        position: 'absolute',
        right: 5,
        bottom: 5,
      }}
    >
      <path stroke="none" d="M0 0h24v24H0z" fill="none" />
      <polyline points="16 20 20 20 20 16" />
      <line x1="14" y1="14" x2="20" y2="20" />
      <polyline points="8 4 4 4 4 8" />
      <line x1="4" y1="4" x2="10" y2="10" />
    </svg>
  );
}

export const controlStyle = {
  background: 'transparent',
  border: 'none',
  cursor: 'nwse-resize',
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/resize-icon.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): ResizeIcon, controlStyle

## Detailed Component Breakdown

### Component/Function: `ResizeIcon`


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

- Potential test files: `web/src/pages/agent/canvas/node/resize-icon.tsx`, `web/src/pages/agent/canvas/node/resize-icon.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [resize-icon.tsx_kw.md](./resize-icon.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.749118*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
