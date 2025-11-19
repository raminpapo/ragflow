# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,174 bytes (1.15 KB)
- **Lines**: 41
- **Words**: 99
- **Characters**: 1,174
- **Last Modified**: 2025-11-19T02:13:24.545585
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
import { useTagIsRenaming } from '@/hooks/knowledge-hooks';
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useTranslation } from 'react-i18next';
import { RenameForm } from './rename-form';

export function RenameDialog({
  hideModal,
  initialName,
}: IModalProps<any> & { initialName: string }) {
  const { t } = useTranslation();
  const loading = useTagIsRenaming();

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>{t('common.rename')}</DialogTitle>
        </DialogHeader>
        <RenameForm
          initialName={initialName}
          hideModal={hideModal}
        ></RenameForm>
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

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): RenameDialog
**Imports** (6): @/components/ui/loading-button, @/hooks/knowledge-hooks, @/interfaces/common, @/pages/add-knowledge/constant, react-i18next, ./rename-form

## Detailed Component Breakdown

### Component/Function: `RenameDialog`


## Dependencies & Imports

- `./rename-form`
- `@/components/ui/loading-button`
- `@/hooks/knowledge-hooks`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/index.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/tag-table/rename-dialog/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.465468*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
