# Documentation: index.tsx

**Path**: `web/src/pages/profile-setting/mcp/import-mcp-dialog/index.tsx`  
**Lines**: 37  
**Size**: 995 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (7 total):
```typescript
import {
import { LoadingButton } from '@/components/ui/loading-button';
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useTranslation } from 'react-i18next';
import { ImportMcpForm } from './import-mcp-form';
          <DialogTitle>{t('mcp.import')}</DialogTitle>
```

**Functions/Constants** (1): ImportMcpDialog


## Detailed Component Walkthrough

### `ImportMcpDialog`
**Type**: Function/Component
**Parameters**: `{
  hideModal,
  onOk,
  loading,
}: IModalProps<any>`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/loading-button, @/interfaces/common, @/pages/add-knowledge/constant, react-i18next
**Relative Imports** (1): ./import-mcp-form

**Related Files in `web/src/pages/profile-setting/mcp/import-mcp-dialog/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`