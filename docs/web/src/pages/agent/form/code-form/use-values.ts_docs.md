# Documentation: use-values.ts

**Path**: `web/src/pages/agent/form/code-form/use-values.ts`  
**Lines**: 48  
**Size**: 1280 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { ProgrammingLanguage } from '@/constants/agent';
import { ICodeForm } from '@/interfaces/database/agent';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { initialCodeValues } from '../../constant';

function convertToArray(args: Record<string, string>) {
  return Object.entries(args).map(([key, value]) => ({
    name: key,
    type: value,
  }));
}

type OutputsFormType = { name: string; type: string };

function convertOutputsToArray({ lang, outputs = {} }: ICodeForm) {
  if (lang === ProgrammingLanguage.Python) {
    return Object.entries(outputs).map(([key, val]) => ({
      name: key,
      type: val.type,
    }));
  }
  return Object.entries(outputs).reduce<OutputsFormType>((pre, [key, val]) => {
    pre.name = key;
    pre.type = val.type;
    return pre;
  }, {} as OutputsFormType);
}

export function useValues(node?: RAGFlowNodeType) {
  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return initialCodeValues;
    }

    return {
      ...formData,
      arguments: convertToArray(formData.arguments),
      outputs: convertOutputsToArray(formData),
    };
  }, [node?.data?.form]);

  return values;
}

```

## Overview

**Imports** (6 total):
```typescript
import { ProgrammingLanguage } from '@/constants/agent';
import { ICodeForm } from '@/interfaces/database/agent';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { initialCodeValues } from '../../constant';
```

**Type Definitions** (1): OutputsFormType

**Functions/Constants** (5): convertToArray, convertOutputsToArray, useValues, values, formData


## Detailed Component Walkthrough

### `convertToArray`
**Type**: Function/Component
**Parameters**: `args: Record<string, string>`

### `convertOutputsToArray`
**Type**: Function/Component
**Parameters**: `{ lang, outputs = {} }: ICodeForm`

### `useValues`
**Type**: Function/Component
**Parameters**: `node?: RAGFlowNodeType`


## Dependencies and Relationships

**External Dependencies** (5): @/constants/agent, @/interfaces/database/agent, @/interfaces/database/flow, lodash, react
**Relative Imports** (1): ../../constant

**Related Files in `web/src/pages/agent/form/code-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-values.ts`, `use-values_test.ts`