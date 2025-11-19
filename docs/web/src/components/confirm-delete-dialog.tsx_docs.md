# Documentation: confirm-delete-dialog.tsx

**Path**: `web/src/components/confirm-delete-dialog.tsx`  
**Lines**: 72  
**Size**: 1782 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (3 total):
```typescript
import {
import { DialogProps } from '@radix-ui/react-dialog';
import { useTranslation } from 'react-i18next';
```

**Interfaces** (1): IProps

**Functions/Constants** (1): ConfirmDeleteDialog


## Detailed Component Walkthrough

### `ConfirmDeleteDialog`
**Type**: Function/Component
**Parameters**: `{
  children,
  title,
  onOk,
  onCancel,
  hidden = false,
  onOpenChange,
  open,
  defaultOpen,
}: IProps & DialogProps`


## Dependencies and Relationships

**External Dependencies** (2): @radix-ui/react-dialog, react-i18next

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_confirm-delete-dialog.tsx`, `confirm-delete-dialog_test.tsx`