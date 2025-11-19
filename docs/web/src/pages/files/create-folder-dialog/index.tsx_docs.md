# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/files/create-folder-dialog/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,050 bytes (1.03 KB)
- **Lines**: 37
- **Words**: 90
- **Characters**: 1,050
- **Last Modified**: 2025-11-19T02:13:24.767588
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { LoadingButton } from '@/components/ui/loading-button';
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useTranslation } from 'react-i18next';
import { CreateFolderForm } from './create-folder-form';

export function CreateFolderDialog({
  hideModal,
  onOk,
  loading,
}: IModalProps<any>) {
  const { t } = useTranslation();

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>{t('fileManager.newFolder')}</DialogTitle>
        </DialogHeader>
        <CreateFolderForm hideModal={hideModal} onOk={onOk}></CreateFolderForm>
        <DialogFooter>
          <LoadingButton type="submit" form={TagRenameId} loading={loading}>
            {t('common.save')}
          </LoadingButton>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/files/create-folder-dialog/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): CreateFolderDialog
**Imports** (5): @/components/ui/loading-button, @/interfaces/common, @/pages/add-knowledge/constant, react-i18next, ./create-folder-form

## Detailed Component Breakdown

### Component/Function: `CreateFolderDialog`


## Dependencies & Imports

- `./create-folder-form`
- `@/components/ui/loading-button`
- `@/interfaces/common`
- `@/pages/add-knowledge/constant`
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

- Potential test files: `web/src/pages/files/create-folder-dialog/index.tsx`, `web/src/pages/files/create-folder-dialog/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.621195*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
