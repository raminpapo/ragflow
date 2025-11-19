# File Documentation: use-show-dialog.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-show-dialog.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,580 bytes (2.52 KB)
- **Lines**: 92
- **Words**: 232
- **Characters**: 2,580
- **Last Modified**: 2025-11-19T02:13:24.667587
- **Extension**: `.ts`

## Original Source

```typescript
import { useFetchTokenListBeforeOtherStep } from '@/components/embed-dialog/use-show-embed-dialog';
import { SharedFrom } from '@/constants/chat';
import { useShowDeleteConfirm } from '@/hooks/common-hooks';
import {
  useCreateSystemToken,
  useFetchSystemTokenList,
  useRemoveSystemToken,
} from '@/hooks/user-setting-hooks';
import { IStats } from '@/interfaces/database/chat';
import { useQueryClient } from '@tanstack/react-query';
import { useCallback } from 'react';

export const useOperateApiKey = (idKey: string, dialogId?: string) => {
  const { removeToken } = useRemoveSystemToken();
  const { createToken, loading: creatingLoading } = useCreateSystemToken();
  const { data: tokenList, loading: listLoading } = useFetchSystemTokenList();

  const showDeleteConfirm = useShowDeleteConfirm();

  const onRemoveToken = (token: string) => {
    showDeleteConfirm({
      onOk: () => removeToken(token),
    });
  };

  const onCreateToken = useCallback(() => {
    createToken({ [idKey]: dialogId });
  }, [createToken, idKey, dialogId]);

  return {
    removeToken: onRemoveToken,
    createToken: onCreateToken,
    tokenList,
    creatingLoading,
    listLoading,
  };
};

type ChartStatsType = {
  [k in keyof IStats]: Array<{ xAxis: string; yAxis: number }>;
};

export const useSelectChartStatsList = (): ChartStatsType => {
  const queryClient = useQueryClient();
  const data = queryClient.getQueriesData({ queryKey: ['fetchStats'] });
  const stats: IStats = (data.length > 0 ? data[0][1] : {}) as IStats;

  return Object.keys(stats).reduce((pre, cur) => {
    const item = stats[cur as keyof IStats];
    if (item.length > 0) {
      pre[cur as keyof IStats] = item.map((x) => ({
        xAxis: x[0] as string,
        yAxis: x[1] as number,
      }));
    }
    return pre;
  }, {} as ChartStatsType);
};

const getUrlWithToken = (token: string, from: string = 'chat') => {
  const { protocol, host } = window.location;
  return `${protocol}//${host}/chat/share?shared_id=${token}&from=${from}`;
};

export const usePreviewChat = (idKey: string) => {
  const { handleOperate } = useFetchTokenListBeforeOtherStep();

  const open = useCallback(
    (t: string) => {
      window.open(
        getUrlWithToken(
          t,
          idKey === 'canvasId' ? SharedFrom.Agent : SharedFrom.Chat,
        ),
        '_blank',
      );
    },
    [idKey],
  );

  const handlePreview = useCallback(async () => {
    const token = await handleOperate();
    if (token) {
      open(token);
    }
  }, [handleOperate, open]);

  return {
    handlePreview,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-show-dialog.ts`.

Contains 0 class(es) and approximately 5 function(s).

## Structure Analysis

**Exports** (3): useOperateApiKey, useSelectChartStatsList, usePreviewChat
**Imports** (6): @/components/embed-dialog/use-show-embed-dialog, @/constants/chat, @/hooks/common-hooks, @/interfaces/database/chat, @tanstack/react-query, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/embed-dialog/use-show-embed-dialog`
- `@/constants/chat`
- `@/hooks/common-hooks`
- `@/interfaces/database/chat`
- `@tanstack/react-query`
- `react`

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

- Potential test files: `web/src/pages/agent/hooks/use-show-dialog.ts`, `web/src/pages/agent/hooks/use-show-dialog.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [use-show-dialog.ts_kw.md](./use-show-dialog.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.619218*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
