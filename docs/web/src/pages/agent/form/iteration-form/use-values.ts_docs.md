# Documentation: use-values.ts

**Path**: `web/src/pages/agent/form/iteration-form/use-values.ts`  
**Lines**: 28  
**Size**: 750 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { initialIterationValues } from '../../constant';
import { OutputObject } from './interface';

function convertToArray(outputObject: OutputObject) {
  return Object.entries(outputObject).map(([key, value]) => ({
    name: key,
    ref: value.ref,
    type: value.type,
  }));
}

export function useValues(node?: RAGFlowNodeType) {
  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return { ...initialIterationValues, outputs: [] };
    }

    return { ...formData, outputs: convertToArray(formData.outputs) };
  }, [node?.data?.form]);

  return values;
}

```

## Overview

**Imports** (5 total):
```typescript
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { initialIterationValues } from '../../constant';
import { OutputObject } from './interface';
```

**Functions/Constants** (4): convertToArray, useValues, values, formData


## Detailed Component Walkthrough

### `convertToArray`
**Type**: Function/Component
**Parameters**: `outputObject: OutputObject`

### `useValues`
**Type**: Function/Component
**Parameters**: `node?: RAGFlowNodeType`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/flow, lodash, react
**Relative Imports** (2): ../../constant, ./interface

**Related Files in `web/src/pages/agent/form/iteration-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-values.ts`, `use-values_test.ts`