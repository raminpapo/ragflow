# Documentation: dynamic-fom-header.tsx

**Path**: `web/src/pages/agent/form/components/dynamic-fom-header.tsx`  
**Lines**: 26  
**Size**: 607 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Button } from '@/components/ui/button';
import { FormLabel } from '@/components/ui/form';
import { Plus } from 'lucide-react';
import { ReactNode } from 'react';

export type FormListHeaderProps = {
  label: ReactNode;
  tooltip?: string;
  onClick?: () => void;
};

export function DynamicFormHeader({
  label,
  tooltip,
  onClick,
}: FormListHeaderProps) {
  return (
    <div className="flex items-center justify-between">
      <FormLabel tooltip={tooltip}>{label}</FormLabel>
      <Button variant={'ghost'} type="button" onClick={onClick}>
        <Plus />
      </Button>
    </div>
  );
}

```

## Overview

**Imports** (4 total):
```typescript
import { Button } from '@/components/ui/button';
import { FormLabel } from '@/components/ui/form';
import { Plus } from 'lucide-react';
import { ReactNode } from 'react';
```

**Type Definitions** (1): FormListHeaderProps

**Functions/Constants** (1): DynamicFormHeader


## Detailed Component Walkthrough

### `DynamicFormHeader`
**Type**: Function/Component
**Parameters**: `{
  label,
  tooltip,
  onClick,
}: FormListHeaderProps`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/button, @/components/ui/form, lucide-react, react

**Related Files in `web/src/pages/agent/form/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dynamic-fom-header.tsx`, `dynamic-fom-header_test.tsx`