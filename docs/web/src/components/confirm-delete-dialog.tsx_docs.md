# File Documentation: confirm-delete-dialog.tsx

## File Metadata
- **Path**: `web/src/components/confirm-delete-dialog.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,782 bytes (1.74 KB)
- **Lines**: 72
- **Words**: 135
- **Characters**: 1,782
- **Last Modified**: 2025-11-19T02:13:24.400584
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  AlertDialog,
  AlertDialogAction,
  AlertDialogCancel,
  AlertDialogContent,
  AlertDialogFooter,
  AlertDialogHeader,
  AlertDialogTitle,
  AlertDialogTrigger,
} from '@/components/ui/alert-dialog';
import { DialogProps } from '@radix-ui/react-dialog';
import { useTranslation } from 'react-i18next';

interface IProps {
  title?: string;
  onOk?: (...args: any[]) => any;
  onCancel?: (...args: any[]) => any;
  hidden?: boolean;
}

export function ConfirmDeleteDialog({
  children,
  title,
  onOk,
  onCancel,
  hidden = false,
  onOpenChange,
  open,
  defaultOpen,
}: IProps & DialogProps) {
  const { t } = useTranslation();

  if (hidden) {
    return children;
  }

  return (
    <AlertDialog
      onOpenChange={onOpenChange}
      open={open}
      defaultOpen={defaultOpen}
    >
      <AlertDialogTrigger asChild>{children}</AlertDialogTrigger>
      <AlertDialogContent
        onSelect={(e) => e.preventDefault()}
        onClick={(e) => e.stopPropagation()}
      >
        <AlertDialogHeader>
          <AlertDialogTitle>
            {title ?? t('common.deleteModalTitle')}
          </AlertDialogTitle>
          {/* <AlertDialogDescription>
            This action cannot be undone. This will permanently delete your
            account and remove your data from our servers.
          </AlertDialogDescription> */}
        </AlertDialogHeader>
        <AlertDialogFooter>
          <AlertDialogCancel onClick={onCancel}>
            {t('common.no')}
          </AlertDialogCancel>
          <AlertDialogAction
            className="bg-state-error text-text-primary"
            onClick={onOk}
          >
            {t('common.yes')}
          </AlertDialogAction>
        </AlertDialogFooter>
      </AlertDialogContent>
    </AlertDialog>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/confirm-delete-dialog.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ConfirmDeleteDialog
**Imports** (2): @radix-ui/react-dialog, react-i18next

## Detailed Component Breakdown

### Component/Function: `ConfirmDeleteDialog`


## Dependencies & Imports

- `@radix-ui/react-dialog`
- `react-i18next`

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

- Potential test files: `web/src/components/confirm-delete-dialog.tsx`, `web/src/components/confirm-delete-dialog.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [confirm-delete-dialog.tsx_kw.md](./confirm-delete-dialog.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.962740*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
