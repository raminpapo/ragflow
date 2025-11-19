# Documentation: handle-icon.tsx

**Path**: `web/src/pages/agent/canvas/node/handle-icon.tsx`  
**Lines**: 21  
**Size**: 404 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (2 total):
```typescript
import { PlusOutlined } from '@ant-design/icons';
import { CSSProperties } from 'react';
```

**Functions/Constants** (3): HandleIcon, RightHandleStyle, LeftHandleStyle


## Detailed Component Walkthrough

### `HandleIcon`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @ant-design/icons, react

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_handle-icon.tsx`, `handle-icon_test.tsx`