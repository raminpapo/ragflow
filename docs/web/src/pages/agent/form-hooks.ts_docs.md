# File Documentation: form-hooks.ts

## File Metadata
- **Path**: `web/src/pages/agent/form-hooks.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,265 bytes (1.24 KB)
- **Lines**: 44
- **Words**: 121
- **Characters**: 1,261
- **Last Modified**: 2025-11-19T02:13:24.582586
- **Extension**: `.ts`

## Original Source

```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { useCallback, useMemo } from 'react';
import { Operator, RestrictedUpstreamMap } from './constant';
import useGraphStore from './store';

export const useBuildFormSelectOptions = (
  operatorName: Operator,
  selfId?: string, // exclude the current node
) => {
  const nodes = useGraphStore((state) => state.nodes);

  const buildCategorizeToOptions = useCallback(
    (toList: string[]) => {
      const excludedNodes: Operator[] = [
        Operator.Note,
        ...(RestrictedUpstreamMap[operatorName] ?? []),
      ];
      return nodes
        .filter(
          (x) =>
            excludedNodes.every((y) => y !== x.data.label) &&
            x.id !== selfId &&
            !toList.some((y) => y === x.id), // filter out selected values ​​in other to fields from the current drop-down box options
        )
        .map((x) => ({ label: x.data.name, value: x.id }));
    },
    [nodes, operatorName, selfId],
  );

  return buildCategorizeToOptions;
};

export const useBuildSortOptions = () => {
  const { t } = useTranslate('flow');

  const options = useMemo(() => {
    return ['data', 'relevance'].map((x) => ({
      value: x,
      label: t(x),
    }));
  }, [t]);
  return options;
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/form-hooks.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useBuildFormSelectOptions, useBuildSortOptions
**Imports** (4): @/hooks/common-hooks, react, ./constant, ./store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./constant`
- `./store`
- `@/hooks/common-hooks`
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

- Potential test files: `web/src/pages/agent/form-hooks.ts`, `web/src/pages/agent/form-hooks.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [form-hooks.ts_kw.md](./form-hooks.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.844756*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
