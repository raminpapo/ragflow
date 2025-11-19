# Documentation: resize-icon.tsx

**Path**: `web/src/pages/agent/canvas/node/resize-icon.tsx`  
**Lines**: 33  
**Size**: 744 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Functions/Constants** (2): ResizeIcon, controlStyle


## Detailed Component Walkthrough

### `ResizeIcon`
**Type**: Function/Component


## Dependencies and Relationships


**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_resize-icon.tsx`, `resize-icon_test.tsx`