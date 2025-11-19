# Documentation: create-agent-dialog.tsx

**Path**: `web/src/pages/agents/create-agent-dialog.tsx`  
**Lines**: 43  
**Size**: 1131 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { ButtonLoading } from '@/components/ui/button';
import {
  Dialog,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useTranslation } from 'react-i18next';
import { CreateAgentForm, CreateAgentFormProps } from './create-agent-form';

type CreateAgentDialogProps = CreateAgentFormProps;

export function CreateAgentDialog({
  hideModal,
  onOk,
  loading,
  shouldChooseAgent,
}: CreateAgentDialogProps) {
  const { t } = useTranslation();

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>{t('flow.createGraph')}</DialogTitle>
        </DialogHeader>
        <CreateAgentForm
          hideModal={hideModal}
          onOk={onOk}
          shouldChooseAgent={shouldChooseAgent}
        ></CreateAgentForm>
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

**Imports** (5 total):
```typescript
import { ButtonLoading } from '@/components/ui/button';
import {
import { TagRenameId } from '@/pages/add-knowledge/constant';
import { useTranslation } from 'react-i18next';
import { CreateAgentForm, CreateAgentFormProps } from './create-agent-form';
```

**Type Definitions** (1): CreateAgentDialogProps

**Functions/Constants** (1): CreateAgentDialog


## Detailed Component Walkthrough

### `CreateAgentDialog`
**Type**: Function/Component
**Parameters**: `{
  hideModal,
  onOk,
  loading,
  shouldChooseAgent,
}: CreateAgentDialogProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/ui/button, @/pages/add-knowledge/constant, react-i18next
**Relative Imports** (1): ./create-agent-form

**Related Files in `web/src/pages/agents/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_create-agent-dialog.tsx`, `create-agent-dialog_test.tsx`