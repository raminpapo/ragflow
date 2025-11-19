# Documentation: use-dropdown-position.ts

**Path**: `web/src/pages/agent/hooks/use-dropdown-position.ts`  
**Lines**: 114  
**Size**: 3103 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { ReactFlowInstance } from '@xyflow/react';
import { useCallback } from 'react';
import {
  DROPDOWN_HORIZONTAL_OFFSET,
  DROPDOWN_VERTICAL_OFFSET,
  HALF_PLACEHOLDER_NODE_WIDTH,
} from '../constant';

/**
 * Dropdown position calculation Hook
 * Responsible for calculating dropdown menu position relative to placeholder node
 */
export const useDropdownPosition = (
  reactFlowInstance?: ReactFlowInstance<any, any>,
) => {
  /**
   * Calculate dropdown menu position
   * @param clientX Mouse click screen X coordinate
   * @param clientY Mouse click screen Y coordinate
   * @returns Dropdown menu screen coordinates
   */
  const calculateDropdownPosition = useCallback(
    (clientX: number, clientY: number) => {
      if (!reactFlowInstance) {
        return { x: clientX, y: clientY };
      }

      // Convert screen coordinates to flow coordinates
      const placeholderNodePosition = reactFlowInstance.screenToFlowPosition({
        x: clientX,
        y: clientY,
      });

      // Calculate dropdown position in flow coordinate system
      const dropdownFlowPosition = {
        x:
          placeholderNodePosition.x +
          HALF_PLACEHOLDER_NODE_WIDTH +
          DROPDOWN_HORIZONTAL_OFFSET,
        y: placeholderNodePosition.y - DROPDOWN_VERTICAL_OFFSET,
      };

      // Convert flow coordinates back to screen coordinates
      const dropdownScreenPosition =
        reactFlowInstance.flowToScreenPosition(dropdownFlowPosition);

      return {
        x: dropdownScreenPosition.x,
        y: dropdownScreenPosition.y,
      };
    },
    [reactFlowInstance],
  );

  /**
   * Calculate placeholder node flow coordinate position
   * @param clientX Mouse click screen X coordinate
   * @param clientY Mouse click screen Y coordinate
   * @returns Placeholder node flow coordinates
   */
  const getPlaceholderNodePosition = useCallback(
    (clientX: number, clientY: number) => {
      if (!reactFlowInstance) {
        return { x: clientX, y: clientY };
      }

      return reactFlowInstance.screenToFlowPosition({
        x: clientX,
        y: clientY,
      });
    },
    [reactFlowInstance],
  );

  /**
   * Convert flow coordinates to screen coordinates
   * @param flowPosition Flow coordinates
   * @returns Screen coordinates
   */
  const flowToScreenPosition = useCallback(
    (flowPosition: { x: number; y: number }) => {
      if (!reactFlowInstance) {
        return flowPosition;
      }

      return reactFlowInstance.flowToScreenPosition(flowPosition);
    },
    [reactFlowInstance],
  );

  /**
   * Convert screen coordinates to flow coordinates
   * @param screenPosition Screen coordinates
   * @returns Flow coordinates
   */
  const screenToFlowPosition = useCallback(
    (screenPosition: { x: number; y: number }) => {
      if (!reactFlowInstance) {
        return screenPosition;
      }

      return reactFlowInstance.screenToFlowPosition(screenPosition);
    },
    [reactFlowInstance],
  );

  return {
    calculateDropdownPosition,
    getPlaceholderNodePosition,
    flowToScreenPosition,
    screenToFlowPosition,
  };
};

```

## Overview

**Imports** (3 total):
```typescript
import { ReactFlowInstance } from '@xyflow/react';
import { useCallback } from 'react';
import {
```

**Functions/Constants** (8): useDropdownPosition, calculateDropdownPosition, placeholderNodePosition, dropdownFlowPosition, dropdownScreenPosition, getPlaceholderNodePosition, flowToScreenPosition, screenToFlowPosition


## Detailed Component Walkthrough

### `useDropdownPosition`
**Type**: Function/Component
**Parameters**: `
  reactFlowInstance?: ReactFlowInstance<any, any>,
`


## Dependencies and Relationships

**External Dependencies** (2): @xyflow/react, react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-dropdown-position.ts`, `use-dropdown-position_test.ts`