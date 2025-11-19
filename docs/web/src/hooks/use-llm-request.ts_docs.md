# File Documentation: use-llm-request.ts

## File Metadata
- **Path**: `web/src/hooks/use-llm-request.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,287 bytes (1.26 KB)
- **Lines**: 48
- **Words**: 117
- **Characters**: 1,287
- **Last Modified**: 2025-11-19T02:13:24.491585
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/hooks/use-llm-request.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (4): enum, useFetchLlmList, useSelectFlatLlmList, useFindLlmByUuid
**Imports** (4): @/constants/knowledge, @/services/user-service, @tanstack/react-query, @/utils/llm-util

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/knowledge`
- `@/services/user-service`
- `@/utils/llm-util`
- `@tanstack/react-query`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

No specific performance or security concerns detected in automated analysis.

## Related Files

- Potential test files: `web/src/hooks/use-llm-request.ts`, `web/src/hooks/use-llm-request.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [use-llm-request.ts_kw.md](./use-llm-request.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.917295*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
