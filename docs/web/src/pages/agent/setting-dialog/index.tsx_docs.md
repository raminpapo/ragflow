# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/setting-dialog/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,304 bytes (1.27 KB)
- **Lines**: 49
- **Words**: 105
- **Characters**: 1,304
- **Last Modified**: 2025-11-19T02:13:24.674587
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/setting-dialog/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SettingDialog
**Imports** (5): @/components/ui/button, @/hooks/use-agent-request, @/interfaces/common, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `SettingDialog`


## Dependencies & Imports

- `@/components/ui/button`
- `@/hooks/use-agent-request`
- `@/interfaces/common`
- `react-i18next`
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

- Potential test files: `web/src/pages/agent/setting-dialog/index.tsx`, `web/src/pages/agent/setting-dialog/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.700584*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
