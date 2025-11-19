# Documentation: hooks.ts

**Path**: `web/src/components/pdf-previewer/hooks.ts`  
**Lines**: 19  
**Size**: 447 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import axios from 'axios';
import { useCallback, useEffect, useState } from 'react';

export const useCatchDocumentError = (url: string) => {
  const [error, setError] = useState<string>('');

  const fetchDocument = useCallback(async () => {
    const { data } = await axios.get(url);
    if (data.code !== 0) {
      setError(data?.message);
    }
  }, [url]);
  useEffect(() => {
    fetchDocument();
  }, [fetchDocument]);

  return error;
};

```

## Overview

**Imports** (2 total):
```typescript
import axios from 'axios';
import { useCallback, useEffect, useState } from 'react';
```

**Functions/Constants** (2): useCatchDocumentError, fetchDocument


## Detailed Component Walkthrough

### `useCatchDocumentError`
**Type**: Function/Component
**Parameters**: `url: string`


## Dependencies and Relationships

**External Dependencies** (2): axios, react

**Related Files in `web/src/components/pdf-previewer/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.ts`, `hooks_test.ts`