# Documentation: use-calculate-sheet-right.ts

**Path**: `web/src/pages/agent/hooks/use-calculate-sheet-right.ts`  
**Lines**: 9  
**Size**: 234 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useSize } from 'ahooks';

export function useCalculateSheetRight() {
  const size = useSize(document.querySelector('body'));
  const bodyWidth = size?.width ?? 0;

  return bodyWidth > 1800 ? 'right-[620px]' : `right-1/3`;
}

```

## Overview

**Imports** (1 total):
```typescript
import { useSize } from 'ahooks';
```

**Functions/Constants** (3): useCalculateSheetRight, size, bodyWidth


## Detailed Component Walkthrough

### `useCalculateSheetRight`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): ahooks

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-calculate-sheet-right.ts`, `use-calculate-sheet-right_test.ts`