# File Documentation: operator-item-list.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/dropdown/operator-item-list.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,179 bytes (3.10 KB)
- **Lines**: 105
- **Words**: 271
- **Characters**: 3,179
- **Last Modified**: 2025-11-19T02:13:24.567586
- **Extension**: `.tsx`

## Original Source

```tsx
import { DropdownMenuItem } from '@/components/ui/dropdown-menu';
import {
  Tooltip,
  TooltipContent,
  TooltipTrigger,
} from '@/components/ui/tooltip';
import { Operator } from '@/constants/agent';
import { IModalProps } from '@/interfaces/common';
import { AgentInstanceContext, HandleContext } from '@/pages/agent/context';
import OperatorIcon from '@/pages/agent/operator-icon';
import { Position } from '@xyflow/react';
import { lowerFirst } from 'lodash';
import { createContext, useContext } from 'react';
import { useTranslation } from 'react-i18next';

export type OperatorItemProps = {
  operators: Operator[];
  isCustomDropdown?: boolean;
  mousePosition?: { x: number; y: number };
};

export const HideModalContext = createContext<IModalProps<any>['showModal']>(
  () => {},
);
export const OnNodeCreatedContext = createContext<
  ((newNodeId: string) => void) | undefined
>(undefined);

export function OperatorItemList({
  operators,
  isCustomDropdown = false,
  mousePosition,
}: OperatorItemProps) {
  const { addCanvasNode } = useContext(AgentInstanceContext);
  const handleContext = useContext(HandleContext);
  const hideModal = useContext(HideModalContext);
  const onNodeCreated = useContext(OnNodeCreatedContext);
  const { t } = useTranslation();

  const handleClick =
    (operator: Operator): React.MouseEventHandler<HTMLElement> =>
    (e) => {
      const contextData = handleContext || {
        nodeId: '',
        id: '',
        type: 'source' as const,
        position: Position.Right,
        isFromConnectionDrag: true,
      };

      const mockEvent = mousePosition
        ? {
            clientX: mousePosition.x,
            clientY: mousePosition.y,
          }
        : e;

      const newNodeId = addCanvasNode(operator, contextData)(mockEvent);

      if (onNodeCreated && newNodeId) {
        onNodeCreated(newNodeId);
      }

      hideModal?.();
    };

  const renderOperatorItem = (operator: Operator) => {
    const commonContent = (
      <div className="hover:bg-background-card py-1 px-3 cursor-pointer rounded-sm flex gap-2 items-center justify-start">
        <OperatorIcon name={operator} />
        {t(`flow.${lowerFirst(operator)}`)}
      </div>
    );

    return (
      <Tooltip key={operator}>
        <TooltipTrigger asChild>
          {isCustomDropdown ? (
            <li onClick={handleClick(operator)}>{commonContent}</li>
          ) : (
            <DropdownMenuItem
              key={operator}
              className="hover:bg-background-card py-1 px-3 cursor-pointer rounded-sm flex gap-2 items-center justify-start"
              onClick={handleClick(operator)}
              onSelect={() => hideModal?.()}
            >
              <OperatorIcon name={operator} />
              {t(`flow.${lowerFirst(operator)}`)}
            </DropdownMenuItem>
          )}
        </TooltipTrigger>
        <TooltipContent side="right" sideOffset={24}>
          <p>{t(`flow.${lowerFirst(operator)}Description`)}</p>
        </TooltipContent>
      </Tooltip>
    );
  };

  return (
    <ul className="space-y-2 text-text-primary font-normal">
      {operators.map(renderOperatorItem)}
    </ul>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/dropdown/operator-item-list.tsx`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (4): type, HideModalContext, OnNodeCreatedContext, OperatorItemList
**Imports** (9): @/components/ui/dropdown-menu, @/constants/agent, @/interfaces/common, @/pages/agent/context, @/pages/agent/operator-icon, @xyflow/react, lodash, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `HideModalContext`

### Component/Function: `OnNodeCreatedContext`

### Component/Function: `OperatorItemList`


## Dependencies & Imports

- `@/components/ui/dropdown-menu`
- `@/constants/agent`
- `@/interfaces/common`
- `@/pages/agent/context`
- `@/pages/agent/operator-icon`
- `@xyflow/react`
- `lodash`
- `react-i18next`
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

- Potential test files: `web/src/pages/agent/canvas/node/dropdown/operator-item-list.tsx`, `web/src/pages/agent/canvas/node/dropdown/operator-item-list.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

21 keywords identified. See [operator-item-list.tsx_kw.md](./operator-item-list.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.668792*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
