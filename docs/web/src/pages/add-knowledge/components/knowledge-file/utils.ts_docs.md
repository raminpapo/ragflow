# Documentation: utils.ts

**Path**: `web/src/pages/add-knowledge/components/knowledge-file/utils.ts`  
**Lines**: 7  
**Size**: 178 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { RunningStatus } from './constant';

export const isParserRunning = (text: RunningStatus) => {
  const isRunning = text === RunningStatus.RUNNING;
  return isRunning;
};

```

## Overview

**Imports** (1 total):
```typescript
import { RunningStatus } from './constant';
```

**Functions/Constants** (2): isParserRunning, isRunning


## Detailed Component Walkthrough

### `isParserRunning`
**Type**: Function/Component
**Parameters**: `text: RunningStatus`


## Dependencies and Relationships

**Relative Imports** (1): ./constant

**Related Files in `web/src/pages/add-knowledge/components/knowledge-file/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_utils.ts`, `utils_test.ts`