# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/import-mcp-dialog/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 995 bytes (0.97 KB)
- **Lines**: 37
- **Words**: 85
- **Characters**: 995
- **Last Modified**: 2025-11-19T02:13:24.799588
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
import { ImportMcpForm } from './import-mcp-form';

export function ImportMcpDialog({
  hideModal,
  onOk,
  loading,
}: IModalProps<any>) {
  const { t } = useTranslation();

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>{t('mcp.import')}</DialogTitle>
        </DialogHeader>
        <ImportMcpForm hideModal={hideModal} onOk={onOk}></ImportMcpForm>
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

This is a TypeScript React Component located at `web/src/pages/profile-setting/mcp/import-mcp-dialog/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ImportMcpDialog
**Imports** (5): @/components/ui/loading-button, @/interfaces/common, @/pages/add-knowledge/constant, react-i18next, ./import-mcp-form

## Detailed Component Breakdown

### Component/Function: `ImportMcpDialog`


## Dependencies & Imports

- `./import-mcp-form`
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

- Potential test files: `web/src/pages/profile-setting/mcp/import-mcp-dialog/index.tsx`, `web/src/pages/profile-setting/mcp/import-mcp-dialog/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.972484*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
