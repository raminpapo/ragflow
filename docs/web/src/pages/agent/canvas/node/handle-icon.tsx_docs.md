# File Documentation: handle-icon.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/handle-icon.tsx`
- **Type**: TypeScript React Component
- **Size**: 404 bytes (0.39 KB)
- **Lines**: 21
- **Words**: 39
- **Characters**: 404
- **Last Modified**: 2025-11-19T02:13:24.568586
- **Extension**: `.tsx`

## Original Source

```tsx
import { PlusOutlined } from '@ant-design/icons';
import { CSSProperties } from 'react';

export const HandleIcon = () => {
  return (
    <PlusOutlined
      style={{ fontSize: 6, color: 'white', position: 'absolute', zIndex: 10 }}
    />
  );
};

export const RightHandleStyle: CSSProperties = {
  right: 0,
};

export const LeftHandleStyle: CSSProperties = {
  left: 0,
};

export default HandleIcon;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/handle-icon.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (4): HandleIcon, RightHandleStyle, LeftHandleStyle, HandleIcon
**Imports** (2): @ant-design/icons, react

## Detailed Component Breakdown

### Component/Function: `HandleIcon`


## Dependencies & Imports

- `@ant-design/icons`
- `react`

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

- Potential test files: `web/src/pages/agent/canvas/node/handle-icon.tsx`, `web/src/pages/agent/canvas/node/handle-icon.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [handle-icon.tsx_kw.md](./handle-icon.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.684088*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
