# File Documentation: use-dataflow-request.ts

## File Metadata
- **Path**: `web/src/hooks/use-dataflow-request.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,380 bytes (2.32 KB)
- **Lines**: 92
- **Words**: 197
- **Characters**: 2,380
- **Last Modified**: 2025-11-19T02:13:24.490585
- **Extension**: `.ts`

## Original Source

```typescript
import message from '@/components/ui/message';
import { IFlow } from '@/interfaces/database/agent';
import dataflowService from '@/services/dataflow-service';
import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query';
import { useTranslation } from 'react-i18next';
import { useParams } from 'umi';

export const enum DataflowApiAction {
  ListDataflow = 'listDataflow',
  RemoveDataflow = 'removeDataflow',
  FetchDataflow = 'fetchDataflow',
  RunDataflow = 'runDataflow',
  SetDataflow = 'setDataflow',
}

export const useRemoveDataflow = () => {
  const queryClient = useQueryClient();
  const { t } = useTranslation();

  const {
    data,
    isPending: loading,
    mutateAsync,
  } = useMutation({
    mutationKey: [DataflowApiAction.RemoveDataflow],
    mutationFn: async (ids: string[]) => {
      const { data } = await dataflowService.removeDataflow({
        canvas_ids: ids,
      });
      if (data.code === 0) {
        queryClient.invalidateQueries({
          queryKey: [DataflowApiAction.ListDataflow],
        });

        message.success(t('message.deleted'));
      }
      return data.code;
    },
  });

  return { data, loading, removeDataflow: mutateAsync };
};

export const useSetDataflow = () => {
  const queryClient = useQueryClient();
  const { t } = useTranslation();

  const {
    data,
    isPending: loading,
    mutateAsync,
  } = useMutation({
    mutationKey: [DataflowApiAction.SetDataflow],
    mutationFn: async (params: Partial<IFlow>) => {
      const { data } = await dataflowService.setDataflow(params);
      if (data.code === 0) {
        queryClient.invalidateQueries({
          queryKey: [DataflowApiAction.FetchDataflow],
        });

        message.success(t(`message.${params.id ? 'modified' : 'created'}`));
      }
      return data?.code;
    },
  });

  return { data, loading, setDataflow: mutateAsync };
};

export const useFetchDataflow = () => {
  const { id } = useParams();

  const {
    data,
    isFetching: loading,
    refetch,
  } = useQuery<IFlow>({
    queryKey: [DataflowApiAction.FetchDataflow, id],
    gcTime: 0,
    initialData: {} as IFlow,
    enabled: !!id,
    refetchOnWindowFocus: false,
    queryFn: async () => {
      const { data } = await dataflowService.fetchDataflow(id);

      return data?.data ?? ({} as IFlow);
    },
  });

  return { data, loading, refetch };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/hooks/use-dataflow-request.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (4): enum, useRemoveDataflow, useSetDataflow, useFetchDataflow
**Imports** (6): @/components/ui/message, @/interfaces/database/agent, @/services/dataflow-service, @tanstack/react-query, react-i18next, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/ui/message`
- `@/interfaces/database/agent`
- `@/services/dataflow-service`
- `@tanstack/react-query`
- `react-i18next`
- `umi`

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

- Potential test files: `web/src/hooks/use-dataflow-request.ts`, `web/src/hooks/use-dataflow-request.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [use-dataflow-request.ts_kw.md](./use-dataflow-request.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.899297*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
