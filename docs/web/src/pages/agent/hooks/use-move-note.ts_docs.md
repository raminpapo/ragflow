# Documentation: use-move-note.ts

**Path**: `web/src/pages/agent/hooks/use-move-note.ts`  
**Lines**: 36  
**Size**: 826 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useMouse } from 'ahooks';
import { useCallback, useEffect, useRef, useState } from 'react';

export function useMoveNote() {
  const ref = useRef<SVGSVGElement>(null);
  const mouse = useMouse();
  const [imgVisible, setImgVisible] = useState(false);

  const toggleVisible = useCallback((visible: boolean) => {
    setImgVisible(visible);
  }, []);

  const showImage = useCallback(() => {
    toggleVisible(true);
  }, [toggleVisible]);

  const hideImage = useCallback(() => {
    toggleVisible(false);
  }, [toggleVisible]);

  useEffect(() => {
    if (ref.current) {
      ref.current.style.top = `${mouse.clientY - 70}px`;
      ref.current.style.left = `${mouse.clientX + 10}px`;
    }
  }, [mouse.clientX, mouse.clientY]);

  return {
    ref,
    showImage,
    hideImage,
    mouse,
    imgVisible,
  };
}

```

## Overview

**Imports** (2 total):
```typescript
import { useMouse } from 'ahooks';
import { useCallback, useEffect, useRef, useState } from 'react';
```

**Functions/Constants** (6): useMoveNote, ref, mouse, toggleVisible, showImage, hideImage


## Detailed Component Walkthrough

### `useMoveNote`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): ahooks, react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-move-note.ts`, `use-move-note_test.ts`