# Documentation: form-hooks.ts

**Path**: `web/src/pages/agent/form-hooks.ts`  
**Lines**: 44  
**Size**: 1261 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (4 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { useCallback, useMemo } from 'react';
import { Operator, RestrictedUpstreamMap } from './constant';
import useGraphStore from './store';
```

**Functions/Constants** (6): useBuildFormSelectOptions, nodes, buildCategorizeToOptions, excludedNodes, useBuildSortOptions, options


## Detailed Component Walkthrough

### `useBuildFormSelectOptions`
**Type**: Function/Component
**Parameters**: `
  operatorName: Operator,
  selfId?: string, // exclude the current node
`

### `useBuildSortOptions`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, react
**Relative Imports** (2): ./constant, ./store

**Related Files in `web/src/pages/agent/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_form-hooks.ts`, `form-hooks_test.ts`