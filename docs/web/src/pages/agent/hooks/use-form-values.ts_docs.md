# Documentation: use-form-values.ts

**Path**: `web/src/pages/agent/hooks/use-form-values.ts`  
**Lines**: 21  
**Size**: 448 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';

export function useFormValues(
  defaultValues: Record<string, any>,
  node?: RAGFlowNodeType,
) {
  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return defaultValues;
    }

    return formData;
  }, [defaultValues, node?.data?.form]);

  return values;
}

```

## Overview

**Imports** (3 total):
```typescript
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
```

**Functions/Constants** (3): useFormValues, values, formData


## Detailed Component Walkthrough

### `useFormValues`
**Type**: Function/Component
**Parameters**: `
  defaultValues: Record<string, any>,
  node?: RAGFlowNodeType,
`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/flow, lodash, react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-form-values.ts`, `use-form-values_test.ts`