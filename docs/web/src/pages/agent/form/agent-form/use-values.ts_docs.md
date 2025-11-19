# Documentation: use-values.ts

**Path**: `web/src/pages/agent/form/agent-form/use-values.ts`  
**Lines**: 40  
**Size**: 1058 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useFetchModelId } from '@/hooks/logic-hooks';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { get, isEmpty, omit } from 'lodash';
import { useMemo } from 'react';
import { initialAgentValues } from '../../constant';

// You need to exclude the mcp and tools fields that are not in the form,
// otherwise the form data update will reset the tools or mcp data to an array
function omitToolsAndMcp(values: Record<string, any>) {
  return omit(values, ['mcp', 'tools']);
}

export function useValues(node?: RAGFlowNodeType) {
  const llmId = useFetchModelId();

  const defaultValues = useMemo(
    () => ({
      ...omitToolsAndMcp(initialAgentValues),
      llm_id: llmId,
      prompts: '',
    }),
    [llmId],
  );

  const values = useMemo(() => {
    const formData = node?.data?.form;

    if (isEmpty(formData)) {
      return defaultValues;
    }

    return {
      ...omitToolsAndMcp(formData),
      prompts: get(formData, 'prompts.0.content', ''),
    };
  }, [defaultValues, node?.data?.form]);

  return values;
}

```

## Overview

**Imports** (5 total):
```typescript
import { useFetchModelId } from '@/hooks/logic-hooks';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { get, isEmpty, omit } from 'lodash';
import { useMemo } from 'react';
import { initialAgentValues } from '../../constant';
```

**Functions/Constants** (6): omitToolsAndMcp, useValues, llmId, defaultValues, values, formData


## Detailed Component Walkthrough

### `omitToolsAndMcp`
**Type**: Function/Component
**Parameters**: `values: Record<string, any>`

### `useValues`
**Type**: Function/Component
**Parameters**: `node?: RAGFlowNodeType`


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/logic-hooks, @/interfaces/database/flow, lodash, react
**Relative Imports** (1): ../../constant

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-values.ts`, `use-values_test.ts`