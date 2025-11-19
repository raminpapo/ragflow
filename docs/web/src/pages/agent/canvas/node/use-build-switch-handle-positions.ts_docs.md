# File Documentation: use-build-switch-handle-positions.ts

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/use-build-switch-handle-positions.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,679 bytes (1.64 KB)
- **Lines**: 60
- **Words**: 150
- **Characters**: 1,679
- **Last Modified**: 2025-11-19T02:13:24.577586
- **Extension**: `.ts`

## Original Source

```typescript
import { ISwitchCondition, RAGFlowNodeType } from '@/interfaces/database/flow';
import { useUpdateNodeInternals } from '@xyflow/react';
import get from 'lodash/get';
import { useEffect, useMemo } from 'react';
import { SwitchElseTo } from '../../constant';
import { generateSwitchHandleText } from '../../utils';

export const useBuildSwitchHandlePositions = ({
  data,
  id,
}: {
  id: string;
  data: RAGFlowNodeType['data'];
}) => {
  const updateNodeInternals = useUpdateNodeInternals();

  const conditions: ISwitchCondition[] = useMemo(() => {
    return get(data, 'form.conditions', []);
  }, [data]);

  const positions = useMemo(() => {
    const list: Array<{
      text: string;
      top: number;
      idx: number;
      condition?: ISwitchCondition;
    }> = [];

    [...conditions, ''].forEach((x, idx) => {
      let top = idx === 0 ? 53 : list[idx - 1].top + 10 + 14 + 16 + 16; // case number (Case 1) height + flex gap
      if (idx >= 1) {
        const previousItems = conditions[idx - 1]?.items ?? [];
        if (previousItems.length > 0) {
          // top += 12; // ConditionBlock padding
          top += previousItems.length * 26; // condition variable height
          // top += (previousItems.length - 1) * 25; // operator height
        }
      }

      list.push({
        text:
          idx < conditions.length
            ? generateSwitchHandleText(idx)
            : SwitchElseTo,
        idx,
        top,
        condition: typeof x === 'string' ? undefined : x,
      });
    });

    return list;
  }, [conditions]);

  useEffect(() => {
    updateNodeInternals(id);
  }, [id, updateNodeInternals, conditions]);

  return { positions };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/canvas/node/use-build-switch-handle-positions.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useBuildSwitchHandlePositions
**Imports** (6): @/interfaces/database/flow, @xyflow/react, lodash/get, react, ../../constant, ../../utils

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../constant`
- `../../utils`
- `@/interfaces/database/flow`
- `@xyflow/react`
- `lodash/get`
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

- Potential test files: `web/src/pages/agent/canvas/node/use-build-switch-handle-positions.ts`, `web/src/pages/agent/canvas/node/use-build-switch-handle-positions.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-build-switch-handle-positions.ts_kw.md](./use-build-switch-handle-positions.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.785416*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
