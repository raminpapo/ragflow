# File Documentation: table-skeleton.tsx

## File Metadata
- **Path**: `web/src/components/table-skeleton.tsx`
- **Type**: TypeScript React Component
- **Size**: 862 bytes (0.84 KB)
- **Lines**: 34
- **Words**: 80
- **Characters**: 862
- **Last Modified**: 2025-11-19T02:13:24.464584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/table-skeleton.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (2): TableSkeleton, TableEmpty
**Imports** (4): i18next, lucide-react, react, ./ui/table

## Detailed Component Breakdown

### Component/Function: `Row`

### Component/Function: `TableSkeleton`

### Component/Function: `TableEmpty`


## Dependencies & Imports

- `./ui/table`
- `i18next`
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

- Potential test files: `web/src/components/table-skeleton.tsx`, `web/src/components/table-skeleton.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [table-skeleton.tsx_kw.md](./table-skeleton.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.511378*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
