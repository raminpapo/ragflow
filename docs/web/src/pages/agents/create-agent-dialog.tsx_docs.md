# File Documentation: create-agent-dialog.tsx

## File Metadata
- **Path**: `web/src/pages/agents/create-agent-dialog.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,131 bytes (1.10 KB)
- **Lines**: 43
- **Words**: 85
- **Characters**: 1,131
- **Last Modified**: 2025-11-19T02:13:24.681587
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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agents/create-agent-dialog.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): CreateAgentDialog
**Imports** (4): @/components/ui/button, @/pages/add-knowledge/constant, react-i18next, ./create-agent-form

## Detailed Component Breakdown

### Component/Function: `CreateAgentDialog`


## Dependencies & Imports

- `./create-agent-form`
- `@/components/ui/button`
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

- Potential test files: `web/src/pages/agents/create-agent-dialog.tsx`, `web/src/pages/agents/create-agent-dialog.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [create-agent-dialog.tsx_kw.md](./create-agent-dialog.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.792336*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
