# Documentation: use-build-options.tsx

**Path**: `web/src/pages/agent/hooks/use-build-options.tsx`  
**Lines**: 20  
**Size**: 613 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { buildNodeOutputOptions } from '@/utils/canvas-util';
import { useMemo } from 'react';
import { Operator } from '../constant';
import OperatorIcon from '../operator-icon';
import useGraphStore from '../store';

export function useBuildNodeOutputOptions(nodeId?: string) {
  const nodes = useGraphStore((state) => state.nodes);
  const edges = useGraphStore((state) => state.edges);

  return useMemo(() => {
    return buildNodeOutputOptions({
      nodes,
      edges,
      nodeId,
      Icon: ({ name }) => <OperatorIcon name={name as Operator}></OperatorIcon>,
    });
  }, [edges, nodeId, nodes]);
}

```

## Overview

**Imports** (5 total):
```typescript
import { buildNodeOutputOptions } from '@/utils/canvas-util';
import { useMemo } from 'react';
import { Operator } from '../constant';
import OperatorIcon from '../operator-icon';
import useGraphStore from '../store';
```

**Functions/Constants** (3): useBuildNodeOutputOptions, nodes, edges


## Detailed Component Walkthrough

### `useBuildNodeOutputOptions`
**Type**: Function/Component
**Parameters**: `nodeId?: string`


## Dependencies and Relationships

**External Dependencies** (2): @/utils/canvas-util, react
**Relative Imports** (3): ../constant, ../operator-icon, ../store

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-build-options.tsx`, `use-build-options_test.tsx`