# File Documentation: bulk-operate-bar.tsx

## File Metadata
- **Path**: `web/src/components/bulk-operate-bar.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,785 bytes (1.74 KB)
- **Lines**: 63
- **Words**: 167
- **Characters**: 1,785
- **Last Modified**: 2025-11-19T02:13:24.396584
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import { Card, CardContent } from '@/components/ui/card';
import { cn } from '@/lib/utils';
import { BrushCleaning } from 'lucide-react';
import { ReactNode, useCallback } from 'react';
import { ConfirmDeleteDialog } from './confirm-delete-dialog';
import { Separator } from './ui/separator';

export type BulkOperateItemType = {
  id: string;
  label: ReactNode;
  icon: ReactNode;
  onClick(): void;
};

type BulkOperateBarProps = {
  list: BulkOperateItemType[];
  count: number;
  className?: string;
};

export function BulkOperateBar({
  list,
  count,
  className,
}: BulkOperateBarProps) {
  const isDeleteItem = useCallback((id: string) => {
    return id === 'delete';
  }, []);

  return (
    <Card className={cn('mb-4', className)}>
      <CardContent className="p-1 pl-5 flex items-center gap-6">
        <section className="text-text-sub-title-invert flex items-center gap-2">
          <span>Selected: {count} Files</span>
          <BrushCleaning className="size-3" />
        </section>
        <Separator orientation={'vertical'} className="h-3"></Separator>
        <ul className="flex gap-2">
          {list.map((x) => (
            <li
              key={x.id}
              className={cn({ ['text-state-error']: isDeleteItem(x.id) })}
            >
              <ConfirmDeleteDialog
                hidden={!isDeleteItem(x.id)}
                onOk={x.onClick}
              >
                <Button
                  variant={'ghost'}
                  onClick={isDeleteItem(x.id) ? () => {} : x.onClick}
                >
                  {x.icon} {x.label}
                </Button>
              </ConfirmDeleteDialog>
            </li>
          ))}
        </ul>
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/bulk-operate-bar.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): type, BulkOperateBar
**Imports** (7): @/components/ui/button, @/components/ui/card, @/lib/utils, lucide-react, react, ./confirm-delete-dialog, ./ui/separator

## Detailed Component Breakdown

### Component/Function: `BulkOperateBar`


## Dependencies & Imports

- `./confirm-delete-dialog`
- `./ui/separator`
- `@/components/ui/button`
- `@/components/ui/card`
- `@/lib/utils`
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

- Potential test files: `web/src/components/bulk-operate-bar.tsx`, `web/src/components/bulk-operate-bar.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [bulk-operate-bar.tsx_kw.md](./bulk-operate-bar.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.922499*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
