# Documentation: canvas-util.tsx

**Path**: `web/src/utils/canvas-util.tsx`  
**Lines**: 102  
**Size**: 2439 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import {
  AgentStructuredOutputField,
  JsonSchemaDataType,
  Operator,
} from '@/constants/agent';
import { BaseNode } from '@/interfaces/database/agent';

import { Edge } from '@xyflow/react';
import { get, isEmpty } from 'lodash';
import { ComponentType, ReactNode } from 'react';

export function filterAllUpstreamNodeIds(edges: Edge[], nodeIds: string[]) {
  return nodeIds.reduce<string[]>((pre, nodeId) => {
    const currentEdges = edges.filter((x) => x.target === nodeId);

    const upstreamNodeIds: string[] = currentEdges.map((x) => x.source);

    const ids = upstreamNodeIds.concat(
      filterAllUpstreamNodeIds(edges, upstreamNodeIds),
    );

    ids.forEach((x) => {
      if (pre.every((y) => y !== x)) {
        pre.push(x);
      }
    });

    return pre;
  }, []);
}

export function isAgentStructured(id?: string, label?: string) {
  return (
    label === AgentStructuredOutputField && id?.startsWith(`${Operator.Agent}:`)
  );
}

export function buildOutputOptions(
  outputs: Record<string, any> = {},
  nodeId?: string,
  parentLabel?: string | ReactNode,
  icon?: ReactNode,
) {
  return Object.keys(outputs).map((x) => ({
    label: x,
    value: `${nodeId}@${x}`,
    parentLabel,
    icon,
    type: isAgentStructured(nodeId, x)
      ? JsonSchemaDataType.Object
      : outputs[x]?.type,
  }));
}

export function buildNodeOutputOptions({
  nodes,
  edges,
  nodeId,
  Icon,
}: {
  nodes: BaseNode[];
  edges: Edge[];
  nodeId?: string;
  Icon: ComponentType<{ name: string }>;
}) {
  if (!nodeId) {
    return [];
  }
  const upstreamIds = filterAllUpstreamNodeIds(edges, [nodeId]);

  const nodeWithOutputList = nodes.filter(
    (x) =>
      upstreamIds.some((y) => y === x.id) && !isEmpty(x.data?.form?.outputs),
  );

  return nodeWithOutputList
    .filter((x) => x.id !== nodeId)
    .map((x) => ({
      label: x.data.name,
      value: x.id,
      title: x.data.name,
      options: buildOutputOptions(
        x.data.form.outputs,
        x.id,
        x.data.name,
        <Icon name={x.data.name} />,
      ),
    }));
}

export function getStructuredDatatype(value: Record<string, any> | unknown) {
  const dataType = get(value, 'type');
  const arrayItemsType = get(value, 'items.type', JsonSchemaDataType.String);

  const compositeDataType =
    dataType === JsonSchemaDataType.Array
      ? `${dataType}<${arrayItemsType}>`
      : dataType;

  return { dataType, compositeDataType };
}

```

## Overview

**Imports** (5 total):
```typescript
import {
import { BaseNode } from '@/interfaces/database/agent';
import { Edge } from '@xyflow/react';
import { get, isEmpty } from 'lodash';
import { ComponentType, ReactNode } from 'react';
```

**Functions/Constants** (13): filterAllUpstreamNodeIds, currentEdges, upstreamNodeIds, ids, isAgentStructured, buildOutputOptions, buildNodeOutputOptions, upstreamIds, nodeWithOutputList, getStructuredDatatype, dataType, arrayItemsType, compositeDataType


## Detailed Component Walkthrough

### `filterAllUpstreamNodeIds`
**Type**: Function/Component
**Parameters**: `edges: Edge[], nodeIds: string[]`

### `isAgentStructured`
**Type**: Function/Component
**Parameters**: `id?: string, label?: string`

### `buildOutputOptions`
**Type**: Function/Component
**Parameters**: `
  outputs: Record<string, any> = {},
  nodeId?: string,
  parentLabel?: string | ReactNode,
  icon?: ReactNode,
`

### `buildNodeOutputOptions`
**Type**: Function/Component
**Parameters**: `{
  nodes,
  edges,
  nodeId,
  Icon,
}: {
  nodes: BaseNode[];
  edges: Edge[];
  nodeId?: string;
  Icon: ComponentType<{ name: string }>;
}`

### `getStructuredDatatype`
**Type**: Function/Component
**Parameters**: `value: Record<string, any> | unknown`


## Dependencies and Relationships

**External Dependencies** (4): @/interfaces/database/agent, @xyflow/react, lodash, react

**Related Files in `web/src/utils/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_canvas-util.tsx`, `canvas-util_test.tsx`