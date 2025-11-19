# Documentation: use-build-options.ts

**Path**: `web/src/pages/agent/form/iteration-form/use-build-options.ts`  
**Lines**: 32  
**Size**: 853 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { buildOutputOptions } from '@/utils/canvas-util';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { Operator } from '../../constant';
import useGraphStore from '../../store';

export function useBuildSubNodeOutputOptions(nodeId?: string) {
  const { nodes } = useGraphStore((state) => state);

  const nodeOutputOptions = useMemo(() => {
    if (!nodeId) {
      return [];
    }

    const subNodeWithOutputList = nodes.filter(
      (x) =>
        x.parentId === nodeId &&
        x.data.label !== Operator.IterationStart &&
        !isEmpty(x.data?.form?.outputs),
    );

    return subNodeWithOutputList.map((x) => ({
      label: x.data.name,
      value: x.id,
      title: x.data.name,
      options: buildOutputOptions(x.data.form.outputs, x.id),
    }));
  }, [nodeId, nodes]);

  return nodeOutputOptions;
}

```

## Overview

**Imports** (5 total):
```typescript
import { buildOutputOptions } from '@/utils/canvas-util';
import { isEmpty } from 'lodash';
import { useMemo } from 'react';
import { Operator } from '../../constant';
import useGraphStore from '../../store';
```

**Functions/Constants** (3): useBuildSubNodeOutputOptions, nodeOutputOptions, subNodeWithOutputList


## Detailed Component Walkthrough

### `useBuildSubNodeOutputOptions`
**Type**: Function/Component
**Parameters**: `nodeId?: string`


## Dependencies and Relationships

**External Dependencies** (3): @/utils/canvas-util, lodash, react
**Relative Imports** (2): ../../constant, ../../store

**Related Files in `web/src/pages/agent/form/iteration-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-build-options.ts`, `use-build-options_test.ts`