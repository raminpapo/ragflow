# Documentation: index.tsx

**Path**: `web/src/components/rename-dialog/index.tsx`  
**Lines**: 44  
**Size**: 1172 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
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
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { ReactNode } from 'react';
import { useTranslation } from 'react-i18next';
import { ButtonLoading } from '../ui/button';
import { RenameForm } from './rename-form';

export function RenameDialog({
  hideModal,
  initialName,
  onOk,
  loading,
  title,
}: IModalProps<any> & { initialName?: string; title?: ReactNode }) {
  const { t } = useTranslation();

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent className="sm:max-w-[425px]">
        <DialogHeader>
          <DialogTitle>{title || t('common.rename')}</DialogTitle>
        </DialogHeader>
        <RenameForm
          initialName={initialName}
          hideModal={hideModal}
          onOk={onOk}
        ></RenameForm>
        <DialogFooter>
          <ButtonLoading type="submit" form={TagRenameId} loading={loading}>
            {t('common.save')}
          </ButtonLoading>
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
import { IModalProps } from '@/interfaces/common';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { ReactNode } from 'react';
import { useTranslation } from 'react-i18next';
import { ButtonLoading } from '../ui/button';
import { RenameForm } from './rename-form';
```

**Functions/Constants** (1): RenameDialog


## Detailed Component Walkthrough

### `RenameDialog`
**Type**: Function/Component
**Parameters**: `{
  hideModal,
  initialName,
  onOk,
  loading,
  title,
}: IModalProps<any> & { initialName?: string; title?: ReactNode }`


## Dependencies and Relationships

**External Dependencies** (4): @/interfaces/common, @/pages/add-knowledge/constant, react, react-i18next
**Relative Imports** (2): ../ui/button, ./rename-form

**Related Files in `web/src/components/rename-dialog/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`