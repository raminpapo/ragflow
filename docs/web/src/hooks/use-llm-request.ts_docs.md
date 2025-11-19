# Documentation: use-llm-request.ts

**Path**: `web/src/hooks/use-llm-request.ts`  
**Lines**: 48  
**Size**: 1287 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { LlmModelType } from '@/constants/knowledge';
import userService from '@/services/user-service';
import { useQuery } from '@tanstack/react-query';

import {
  IThirdOAIModelCollection as IThirdAiModelCollection,
  IThirdOAIModel,
} from '@/interfaces/database/llm';
import { buildLlmUuid } from '@/utils/llm-util';

export const enum LLMApiAction {
  LlmList = 'llmList',
}

export const useFetchLlmList = (modelType?: LlmModelType) => {
  const { data } = useQuery<IThirdAiModelCollection>({
    queryKey: [LLMApiAction.LlmList],
    initialData: {},
    queryFn: async () => {
      const { data } = await userService.llm_list({ model_type: modelType });

      return data?.data ?? {};
    },
  });

  return data;
};

type IThirdOAIModelWithUuid = IThirdOAIModel & { uuid: string };

export function useSelectFlatLlmList(modelType?: LlmModelType) {
  const llmList = useFetchLlmList(modelType);

  return Object.values(llmList).reduce<IThirdOAIModelWithUuid[]>((pre, cur) => {
    pre.push(...cur.map((x) => ({ ...x, uuid: buildLlmUuid(x) })));

    return pre;
  }, []);
}

export function useFindLlmByUuid(modelType?: LlmModelType) {
  const flatList = useSelectFlatLlmList(modelType);

  return (uuid: string) => {
    return flatList.find((x) => x.uuid === uuid);
  };
}

```

## Overview

**Imports** (5 total):
```typescript
import { LlmModelType } from '@/constants/knowledge';
import userService from '@/services/user-service';
import { useQuery } from '@tanstack/react-query';
import {
import { buildLlmUuid } from '@/utils/llm-util';
```

**Type Definitions** (1): IThirdOAIModelWithUuid

**Functions/Constants** (6): enum, useFetchLlmList, useSelectFlatLlmList, llmList, useFindLlmByUuid, flatList


## Detailed Component Walkthrough

### `useFetchLlmList`
**Type**: Function/Component
**Parameters**: `modelType?: LlmModelType`

### `useSelectFlatLlmList`
**Type**: Function/Component
**Parameters**: `modelType?: LlmModelType`

### `useFindLlmByUuid`
**Type**: Function/Component
**Parameters**: `modelType?: LlmModelType`


## Dependencies and Relationships

**External Dependencies** (4): @/constants/knowledge, @/services/user-service, @tanstack/react-query, @/utils/llm-util

**Related Files in `web/src/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-llm-request.ts`, `use-llm-request_test.ts`