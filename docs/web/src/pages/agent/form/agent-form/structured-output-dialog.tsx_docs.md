# File Documentation: structured-output-dialog.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/structured-output-dialog.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,601 bytes (1.56 KB)
- **Lines**: 57
- **Words**: 134
- **Characters**: 1,601
- **Last Modified**: 2025-11-19T02:13:24.586586
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  JSONSchema,
  JsonSchemaVisualizer,
  SchemaVisualEditor,
} from '@/components/jsonjoy-builder';
import { Button } from '@/components/ui/button';
import {
  Dialog,
  DialogClose,
  DialogContent,
  DialogFooter,
  DialogHeader,
  DialogTitle,
} from '@/components/ui/dialog';
import { IModalProps } from '@/interfaces/common';
import { useCallback, useState } from 'react';
import { useTranslation } from 'react-i18next';

export function StructuredOutputDialog({
  hideModal,
  onOk,
  initialValues,
}: IModalProps<any>) {
  const { t } = useTranslation();
  const [schema, setSchema] = useState<JSONSchema>(initialValues);

  const handleOk = useCallback(() => {
    onOk?.(schema);
  }, [onOk, schema]);

  return (
    <Dialog onOpenChange={hideModal} open>
      <DialogContent className="md:max-w-[1200px] h-[50vh]">
        <DialogHeader>
          <DialogTitle> {t('flow.structuredOutput.configuration')}</DialogTitle>
        </DialogHeader>
        <section className="flex overflow-auto">
          <div className="flex-1">
            <SchemaVisualEditor schema={schema} onChange={setSchema} />
          </div>
          <div className="flex-1">
            <JsonSchemaVisualizer schema={schema} onChange={setSchema} />
          </div>
        </section>
        <DialogFooter>
          <DialogClose asChild>
            <Button variant="outline">{t('common.cancel')}</Button>
          </DialogClose>
          <Button type="button" onClick={handleOk}>
            {t('common.save')}
          </Button>
        </DialogFooter>
      </DialogContent>
    </Dialog>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/agent-form/structured-output-dialog.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): StructuredOutputDialog
**Imports** (4): @/components/ui/button, @/interfaces/common, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `StructuredOutputDialog`


## Dependencies & Imports

- `@/components/ui/button`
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

- Potential test files: `web/src/pages/agent/form/agent-form/structured-output-dialog.tsx`, `web/src/pages/agent/form/agent-form/structured-output-dialog.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [structured-output-dialog.tsx_kw.md](./structured-output-dialog.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.882725*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
