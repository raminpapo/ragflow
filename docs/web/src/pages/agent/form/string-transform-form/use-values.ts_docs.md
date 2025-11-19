# Documentation: use-values.ts

**Path**: `web/src/pages/agent/form/string-transform-form/use-values.ts`  
**Lines**: 34  
**Size**: 823 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import {
  initialStringTransformValues,
  StringTransformMethod,
} from '../../constant';

function transferDelimiters(formData: typeof initialStringTransformValues) {
  return formData.method === StringTransformMethod.Merge
    ? formData.delimiters[0]
    : formData.delimiters;
}

export function useValues(node?: RAGFlowNodeType) {
  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return {
        ...initialStringTransformValues,
        delimiters: transferDelimiters(formData),
      };
    }

    return {
      ...formData,
      delimiters: transferDelimiters(formData),
    };
  }, [node?.data?.form]);

  return values;
}

```

## Overview

**Imports** (4 total):
```typescript
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import {
```

**Functions/Constants** (4): transferDelimiters, useValues, values, formData


## Detailed Component Walkthrough

### `transferDelimiters`
**Type**: Function/Component
**Parameters**: `formData: typeof initialStringTransformValues`

### `useValues`
**Type**: Function/Component
**Parameters**: `node?: RAGFlowNodeType`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/flow, lodash, react

**Related Files in `web/src/pages/agent/form/string-transform-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-values.ts`, `use-values_test.ts`