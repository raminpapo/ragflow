# Documentation: use-values.ts

**Path**: `web/src/pages/agent/form/tavily-form/use-values.ts`  
**Lines**: 24  
**Size**: 659 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { RAGFlowNodeType } from '@/interfaces/database/agent';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { initialTavilyValues } from '../../constant';
import { convertToObjectArray } from '../../utils';

export function useValues(node?: RAGFlowNodeType) {
  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return initialTavilyValues;
    }

    return {
      ...formData,
      include_domains: convertToObjectArray(formData.include_domains),
      exclude_domains: convertToObjectArray(formData.exclude_domains),
    };
  }, [node?.data?.form]);

  return values;
}

```

## Overview

**Imports** (5 total):
```typescript
import { RAGFlowNodeType } from '@/interfaces/database/agent';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { initialTavilyValues } from '../../constant';
import { convertToObjectArray } from '../../utils';
```

**Functions/Constants** (3): useValues, values, formData


## Detailed Component Walkthrough

### `useValues`
**Type**: Function/Component
**Parameters**: `node?: RAGFlowNodeType`


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/agent, lodash, react
**Relative Imports** (2): ../../constant, ../../utils

**Related Files in `web/src/pages/agent/form/tavily-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-values.ts`, `use-values_test.ts`