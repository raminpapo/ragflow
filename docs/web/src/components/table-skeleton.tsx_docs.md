# Documentation: table-skeleton.tsx

**Path**: `web/src/components/table-skeleton.tsx`  
**Lines**: 34  
**Size**: 862 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { t } from 'i18next';
import { Loader2 } from 'lucide-react';
import { PropsWithChildren } from 'react';
import { TableCell, TableRow } from './ui/table';

type IProps = { columnsLength: number };

function Row({ children, columnsLength }: PropsWithChildren & IProps) {
  return (
    <TableRow>
      <TableCell colSpan={columnsLength} className="h-24 text-center">
        {children}
      </TableCell>
    </TableRow>
  );
}

export function TableSkeleton({
  columnsLength,
  children,
}: PropsWithChildren & IProps) {
  return (
    <Row columnsLength={columnsLength}>
      {children || (
        <Loader2 className="animate-spin size-16 inline-block text-gray-400" />
      )}
    </Row>
  );
}

export function TableEmpty({ columnsLength }: { columnsLength: number }) {
  return <Row columnsLength={columnsLength}>{t('common.noResults')}</Row>;
}

```

## Overview

**Imports** (4 total):
```typescript
import { t } from 'i18next';
import { Loader2 } from 'lucide-react';
import { PropsWithChildren } from 'react';
import { TableCell, TableRow } from './ui/table';
```

**Type Definitions** (1): IProps

**Functions/Constants** (3): Row, TableSkeleton, TableEmpty


## Detailed Component Walkthrough

### `Row`
**Type**: Function/Component
**Parameters**: `{ children, columnsLength }: PropsWithChildren & IProps`

### `TableSkeleton`
**Type**: Function/Component
**Parameters**: `{
  columnsLength,
  children,
}: PropsWithChildren & IProps`

### `TableEmpty`
**Type**: Function/Component
**Parameters**: `{ columnsLength }: { columnsLength: number }`


## Dependencies and Relationships

**External Dependencies** (3): i18next, lucide-react, react
**Relative Imports** (1): ./ui/table

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_table-skeleton.tsx`, `table-skeleton_test.tsx`