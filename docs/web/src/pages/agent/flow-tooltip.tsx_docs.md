# Documentation: flow-tooltip.tsx

**Path**: `web/src/pages/agent/flow-tooltip.tsx`  
**Lines**: 20  
**Size**: 461 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import {
  Tooltip,
  TooltipContent,
  TooltipTrigger,
} from '@/components/ui/tooltip';
import { PropsWithChildren } from 'react';
import { useTranslation } from 'react-i18next';

export const RunTooltip = ({ children }: PropsWithChildren) => {
  const { t } = useTranslation();
  return (
    <Tooltip>
      <TooltipTrigger>{children}</TooltipTrigger>
      <TooltipContent>
        <p>{t('flow.testRun')}</p>
      </TooltipContent>
    </Tooltip>
  );
};

```

## Overview

**Imports** (3 total):
```typescript
import {
import { PropsWithChildren } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (1): RunTooltip


## Detailed Component Walkthrough

### `RunTooltip`
**Type**: Function/Component
**Parameters**: `{ children }: PropsWithChildren`


## Dependencies and Relationships

**External Dependencies** (2): react, react-i18next

**Related Files in `web/src/pages/agent/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_flow-tooltip.tsx`, `flow-tooltip_test.tsx`