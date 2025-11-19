# Documentation: build-output-list.ts

**Path**: `web/src/pages/agent/utils/build-output-list.ts`  
**Lines**: 9  
**Size**: 288 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { OutputType } from '../form/components/output';

export function buildOutputList(outputs: Record<string, Record<string, any>>) {
  return Object.entries(outputs).reduce<OutputType[]>((pre, [key, val]) => {
    pre.push({ title: key, type: val.type });
    return pre;
  }, []);
}

```

## Overview

**Imports** (1 total):
```typescript
import { OutputType } from '../form/components/output';
```

**Functions/Constants** (1): buildOutputList


## Detailed Component Walkthrough

### `buildOutputList`
**Type**: Function/Component
**Parameters**: `outputs: Record<string, Record<string, any>>`


## Dependencies and Relationships

**Relative Imports** (1): ../form/components/output

**Related Files in `web/src/pages/agent/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_build-output-list.ts`, `build-output-list_test.ts`