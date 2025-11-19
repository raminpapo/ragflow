# Documentation: index.tsx

**Path**: `web/src/pages/agent/setting-dialog/index.tsx`  
**Lines**: 49  
**Size**: 1304 bytes  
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
import { useSetAgentSetting } from '@/hooks/use-agent-request';
import { IModalProps } from '@/interfaces/common';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import {
  AgentSettingId,
  SettingForm,
  SettingFormSchemaType,
} from './setting-form';

export function SettingDialog({ hideModal }: IModalProps<any>) {
  const { t } = useTranslation();
  const { setAgentSetting } = useSetAgentSetting();

  const submit = useCallback(
    async (values: SettingFormSchemaType) => {
      const code = await setAgentSetting(values);
      if (code === 0) {
        hideModal?.();
      }
    },
    [hideModal, setAgentSetting],
  );

  return (
    <Dialog open onOpenChange={hideModal}>
      <DialogContent>
        <DialogHeader>
          <DialogTitle>{t('common.edit')}</DialogTitle>
        </DialogHeader>
        <SettingForm submit={submit}></SettingForm>
        <DialogFooter>
          <ButtonLoading type="submit" form={AgentSettingId} loading={false}>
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
import { ButtonLoading } from '@/components/ui/button';
import {
import { useSetAgentSetting } from '@/hooks/use-agent-request';
import { IModalProps } from '@/interfaces/common';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import {
```

**Functions/Constants** (3): SettingDialog, submit, code


## Detailed Component Walkthrough

### `SettingDialog`
**Type**: Function/Component
**Parameters**: `{ hideModal }: IModalProps<any>`


## Dependencies and Relationships

**External Dependencies** (5): @/components/ui/button, @/hooks/use-agent-request, @/interfaces/common, react, react-i18next

**Related Files in `web/src/pages/agent/setting-dialog/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`