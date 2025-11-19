# Documentation: structured-output-dialog.tsx

**Path**: `web/src/pages/agent/form/agent-form/structured-output-dialog.tsx`  
**Lines**: 57  
**Size**: 1601 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (6 total):
```typescript
import {
import { Button } from '@/components/ui/button';
import {
import { IModalProps } from '@/interfaces/common';
import { useCallback, useState } from 'react';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (2): StructuredOutputDialog, handleOk


## Detailed Component Walkthrough

### `StructuredOutputDialog`
**Type**: Function/Component
**Parameters**: `{
  hideModal,
  onOk,
  initialValues,
}: IModalProps<any>`


## Dependencies and Relationships

**External Dependencies** (4): @/components/ui/button, @/interfaces/common, react, react-i18next

**Related Files in `web/src/pages/agent/form/agent-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_structured-output-dialog.tsx`, `structured-output-dialog_test.tsx`