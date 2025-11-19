# File Documentation: handle.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/handle.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,641 bytes (2.58 KB)
- **Lines**: 93
- **Words**: 228
- **Characters**: 2,641
- **Last Modified**: 2025-11-19T02:13:24.568586
- **Extension**: `.tsx`

## Original Source

```tsx
import { useSetModalState } from '@/hooks/common-hooks';
import { cn } from '@/lib/utils';
import { Handle, HandleProps, Position } from '@xyflow/react';
import { Plus } from 'lucide-react';
import { useMemo } from 'react';
import { NodeHandleId } from '../../constant';
import { HandleContext } from '../../context';
import { useIsPipeline } from '../../hooks/use-is-pipeline';
import useGraphStore from '../../store';
import { useDropdownManager } from '../context';
import { NextStepDropdown } from './dropdown/next-step-dropdown';

export function CommonHandle({
  className,
  nodeId,
  ...props
}: HandleProps & { nodeId: string }) {
  const { visible, hideModal, showModal } = useSetModalState();
  const { canShowDropdown, setActiveDropdown, clearActiveDropdown } =
    useDropdownManager();
  const { hasChildNode } = useGraphStore((state) => state);
  const isPipeline = useIsPipeline();

  const isConnectable = !(isPipeline && hasChildNode(nodeId)); // Using useMemo will cause isConnectable to not be updated when the subsequent connection line is deleted

  const value = useMemo(
    () => ({
      nodeId,
      id: props.id || undefined,
      type: props.type,
      position: props.position,
      isFromConnectionDrag: false,
    }),
    [nodeId, props.id, props.position, props.type],
  );

  return (
    <HandleContext.Provider value={value}>
      <Handle
        {...props}
        isConnectable={isConnectable}
        className={cn(
          'inline-flex justify-center items-center !bg-accent-primary !border-none group-hover:!size-4 group-hover:!rounded-sm',
          className,
        )}
        onClick={(e) => {
          e.stopPropagation();

          if (!isConnectable) {
            return;
          }

          if (!canShowDropdown()) {
            return;
          }

          setActiveDropdown('handle');
          showModal();
        }}
      >
        <Plus className="size-3 pointer-events-none text-white hidden group-hover:inline-block" />
        {visible && (
          <NextStepDropdown
            nodeId={nodeId}
            hideModal={() => {
              hideModal();
              clearActiveDropdown();
            }}
          >
            <span></span>
          </NextStepDropdown>
        )}
      </Handle>
    </HandleContext.Provider>
  );
}

export function LeftEndHandle({
  isConnectable,
  ...props
}: Omit<HandleProps, 'type' | 'position'>) {
  return (
    <Handle
      isConnectable={isConnectable}
      className="!bg-accent-primary !size-2"
      id={NodeHandleId.End}
      type="target"
      position={Position.Left}
      {...props}
    ></Handle>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/handle.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): CommonHandle, LeftEndHandle
**Imports** (11): @/hooks/common-hooks, @/lib/utils, @xyflow/react, lucide-react, react, ../../constant, ../../context, ../../hooks/use-is-pipeline, ../../store, ../context, ./dropdown/next-step-dropdown

## Detailed Component Breakdown

### Component/Function: `CommonHandle`

### Component/Function: `LeftEndHandle`


## Dependencies & Imports

- `../../constant`
- `../../context`
- `../../hooks/use-is-pipeline`
- `../../store`
- `../context`
- `./dropdown/next-step-dropdown`
- `@/hooks/common-hooks`
- `@/lib/utils`
- `@xyflow/react`
- `lucide-react`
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

- Potential test files: `web/src/pages/agent/canvas/node/handle.tsx`, `web/src/pages/agent/canvas/node/handle.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [handle.tsx_kw.md](./handle.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.687674*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
