# File Documentation: categorize-node.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/categorize-node.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,812 bytes (1.77 KB)
- **Lines**: 53
- **Words**: 157
- **Characters**: 1,812
- **Last Modified**: 2025-11-19T02:13:24.565586
- **Extension**: `.tsx`

## Original Source

```tsx
import { ICategorizeNode } from '@/interfaces/database/flow';
import { NodeProps, Position } from '@xyflow/react';
import { get } from 'lodash';
import { memo } from 'react';
import { LLMLabelCard } from './card';
import { CommonHandle, LeftEndHandle } from './handle';
import { RightHandleStyle } from './handle-icon';
import NodeHeader from './node-header';
import { NodeWrapper } from './node-wrapper';
import { ToolBar } from './toolbar';
import { useBuildCategorizeHandlePositions } from './use-build-categorize-handle-positions';

export function InnerCategorizeNode({
  id,
  data,
  selected,
}: NodeProps<ICategorizeNode>) {
  const { positions } = useBuildCategorizeHandlePositions({ data, id });
  return (
    <ToolBar selected={selected} id={id} label={data.label}>
      <NodeWrapper selected={selected}>
        <LeftEndHandle></LeftEndHandle>

        <NodeHeader id={id} name={data.name} label={data.label}></NodeHeader>

        <section className="flex flex-col gap-2">
          <LLMLabelCard llmId={get(data, 'form.llm_id')}></LLMLabelCard>
          {positions.map((position) => {
            return (
              <div key={position.uuid}>
                <div className={'bg-bg-card rounded-sm p-1 truncate'}>
                  {position.name}
                </div>
                <CommonHandle
                  id={position.uuid}
                  type="source"
                  position={Position.Right}
                  isConnectable
                  style={{ ...RightHandleStyle, top: position.top }}
                  nodeId={id}
                  isConnectableEnd={false}
                ></CommonHandle>
              </div>
            );
          })}
        </section>
      </NodeWrapper>
    </ToolBar>
  );
}

export const CategorizeNode = memo(InnerCategorizeNode);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/categorize-node.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): InnerCategorizeNode, CategorizeNode
**Imports** (11): @/interfaces/database/flow, @xyflow/react, lodash, react, ./card, ./handle, ./handle-icon, ./node-header, ./node-wrapper, ./toolbar, ./use-build-categorize-handle-positions

## Detailed Component Breakdown

### Component/Function: `InnerCategorizeNode`

### Component/Function: `CategorizeNode`


## Dependencies & Imports

- `./card`
- `./handle-icon`
- `./handle`
- `./node-header`
- `./node-wrapper`
- `./toolbar`
- `./use-build-categorize-handle-positions`
- `@/interfaces/database/flow`
- `@xyflow/react`
- `lodash`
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

- Potential test files: `web/src/pages/agent/canvas/node/categorize-node.tsx`, `web/src/pages/agent/canvas/node/categorize-node.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [categorize-node.tsx_kw.md](./categorize-node.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.649578*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
