# Documentation: hooks.ts

**Path**: `web/src/pages/agent/form/relevant-form/hooks.ts`  
**Lines**: 42  
**Size**: 1240 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import pick from 'lodash/pick';
import { useCallback, useEffect } from 'react';
import { IOperatorForm } from '../../interface';
import useGraphStore from '../../store';

export const useBuildRelevantOptions = () => {
  const nodes = useGraphStore((state) => state.nodes);

  const buildRelevantOptions = useCallback(
    (toList: string[]) => {
      return nodes
        .filter(
          (x) => !toList.some((y) => y === x.id), // filter out selected values ​​in other to fields from the current drop-down box options
        )
        .map((x) => ({ label: x.data.name, value: x.id }));
    },
    [nodes],
  );

  return buildRelevantOptions;
};

/**
 *  monitor changes in the connection and synchronize the target to the yes and no fields of the form
 *  similar to the categorize-form's useHandleFormValuesChange method
 * @param param0
 */
export const useWatchConnectionChanges = ({ nodeId, form }: IOperatorForm) => {
  const getNode = useGraphStore((state) => state.getNode);
  const node = getNode(nodeId);

  const watchFormChanges = useCallback(() => {
    if (node) {
      form?.setFieldsValue(pick(node, ['yes', 'no']));
    }
  }, [node, form]);

  useEffect(() => {
    watchFormChanges();
  }, [watchFormChanges]);
};

```

## Overview

**Imports** (4 total):
```typescript
import pick from 'lodash/pick';
import { useCallback, useEffect } from 'react';
import { IOperatorForm } from '../../interface';
import useGraphStore from '../../store';
```

**Functions/Constants** (7): useBuildRelevantOptions, nodes, buildRelevantOptions, useWatchConnectionChanges, getNode, node, watchFormChanges


## Detailed Component Walkthrough

### `useBuildRelevantOptions`
**Type**: Function/Component

### `useWatchConnectionChanges`
**Type**: Function/Component
**Parameters**: `{ nodeId, form }: IOperatorForm`


## Dependencies and Relationships

**External Dependencies** (2): lodash/pick, react
**Relative Imports** (2): ../../interface, ../../store

**Related Files in `web/src/pages/agent/form/relevant-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.ts`, `hooks_test.ts`