# Documentation: utils.ts

**Path**: `web/src/pages/agent/form/begin-form/utils.ts`  
**Lines**: 15  
**Size**: 322 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { BeginQuery } from '../../interface';

export function buildBeginInputListFromObject(
  inputs: Record<string, Omit<BeginQuery, 'key'>>,
) {
  return Object.entries(inputs || {}).reduce<BeginQuery[]>(
    (pre, [key, value]) => {
      pre.push({ ...(value || {}), key });

      return pre;
    },
    [],
  );
}

```

## Overview

**Imports** (1 total):
```typescript
import { BeginQuery } from '../../interface';
```

**Functions/Constants** (1): buildBeginInputListFromObject


## Detailed Component Walkthrough

### `buildBeginInputListFromObject`
**Type**: Function/Component
**Parameters**: `
  inputs: Record<string, Omit<BeginQuery, 'key'>>,
`


## Dependencies and Relationships

**Relative Imports** (1): ../../interface

**Related Files in `web/src/pages/agent/form/begin-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_utils.ts`, `utils_test.ts`