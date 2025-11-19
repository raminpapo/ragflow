# Documentation: use-open-document.ts

**Path**: `web/src/pages/agent/hooks/use-open-document.ts`  
**Lines**: 13  
**Size**: 256 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useCallback } from 'react';

export function useOpenDocument() {
  const openDocument = useCallback(() => {
    window.open(
      'https://ragflow.io/docs/dev/category/agent-components',
      '_blank',
    );
  }, []);

  return openDocument;
}

```

## Overview

**Imports** (1 total):
```typescript
import { useCallback } from 'react';
```

**Functions/Constants** (2): useOpenDocument, openDocument


## Detailed Component Walkthrough

### `useOpenDocument`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (1): react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-open-document.ts`, `use-open-document_test.ts`