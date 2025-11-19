# File Documentation: use-save-graph.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-save-graph.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,656 bytes (2.59 KB)
- **Lines**: 94
- **Words**: 229
- **Characters**: 2,656
- **Last Modified**: 2025-11-19T02:13:24.666587
- **Extension**: `.ts`

## Original Source

```typescript
import {
  useFetchAgent,
  useResetAgent,
  useSetAgent,
} from '@/hooks/use-agent-request';
import { GlobalVariableType } from '@/interfaces/database/agent';
import { RAGFlowNodeType } from '@/interfaces/database/flow';
import { formatDate } from '@/utils/date';
import { useDebounceEffect } from 'ahooks';
import { useCallback, useEffect, useState } from 'react';
import { useParams } from 'umi';
import useGraphStore from '../store';
import { useBuildDslData } from './use-build-dsl';

export const useSaveGraph = (showMessage: boolean = true) => {
  const { data } = useFetchAgent();
  const { setAgent, loading } = useSetAgent(showMessage);
  const { id } = useParams();
  const { buildDslData } = useBuildDslData();

  const saveGraph = useCallback(
    async (
      currentNodes?: RAGFlowNodeType[],
      otherParam?: { globalVariables: Record<string, GlobalVariableType> },
    ) => {
      return setAgent({
        id,
        title: data.title,
        dsl: buildDslData(currentNodes, otherParam),
      });
    },
    [setAgent, data, id, buildDslData],
  );

  return { saveGraph, loading };
};

export const useSaveGraphBeforeOpeningDebugDrawer = (show: () => void) => {
  const { saveGraph, loading } = useSaveGraph();
  const { resetAgent } = useResetAgent();

  const handleRun = useCallback(
    async (nextNodes?: RAGFlowNodeType[]) => {
      const saveRet = await saveGraph(nextNodes);
      if (saveRet?.code === 0) {
        // Call the reset api before opening the run drawer each time
        const resetRet = await resetAgent();
        // After resetting, all previous messages will be cleared.
        if (resetRet?.code === 0) {
          show();
        }
      }
    },
    [saveGraph, resetAgent, show],
  );

  return { handleRun, loading };
};

export const useWatchAgentChange = (chatDrawerVisible: boolean) => {
  const [time, setTime] = useState<string>();
  const nodes = useGraphStore((state) => state.nodes);
  const edges = useGraphStore((state) => state.edges);
  const { saveGraph } = useSaveGraph(false);
  const { data: flowDetail } = useFetchAgent();

  const setSaveTime = useCallback((updateTime: number) => {
    setTime(formatDate(updateTime));
  }, []);

  useEffect(() => {
    setSaveTime(flowDetail?.update_time);
  }, [flowDetail, setSaveTime]);

  const saveAgent = useCallback(async () => {
    if (!chatDrawerVisible) {
      const ret = await saveGraph();
      setSaveTime(ret.data.update_time);
    }
  }, [chatDrawerVisible, saveGraph, setSaveTime]);

  useDebounceEffect(
    () => {
      saveAgent();
    },
    [nodes, edges],
    {
      wait: 1000 * 20,
    },
  );

  return time;
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-save-graph.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): useSaveGraph, useSaveGraphBeforeOpeningDebugDrawer, useWatchAgentChange
**Imports** (8): @/interfaces/database/agent, @/interfaces/database/flow, @/utils/date, ahooks, react, umi, ../store, ./use-build-dsl

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../store`
- `./use-build-dsl`
- `@/interfaces/database/agent`
- `@/interfaces/database/flow`
- `@/utils/date`
- `ahooks`
- `react`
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

- Potential test files: `web/src/pages/agent/hooks/use-save-graph.ts`, `web/src/pages/agent/hooks/use-save-graph.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [use-save-graph.ts_kw.md](./use-save-graph.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.607759*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
