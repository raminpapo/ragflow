# File Documentation: updates.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/data-operations-form/updates.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,919 bytes (1.87 KB)
- **Lines**: 63
- **Words**: 169
- **Characters**: 1,919
- **Last Modified**: 2025-11-19T02:13:24.609586
- **Extension**: `.tsx`

## Original Source

```tsx
import { KeyInput } from '@/components/key-input';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Button } from '@/components/ui/button';
import { Separator } from '@/components/ui/separator';
import { X } from 'lucide-react';
import { ReactNode } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { DynamicFormHeader } from '../components/dynamic-fom-header';
import { PromptEditor } from '../components/prompt-editor';

type SelectKeysProps = {
  name: string;
  label: ReactNode;
  tooltip?: string;
  keyField: string;
  valueField: string;
};
export function Updates({
  name,
  label,
  tooltip,
  keyField,
  valueField,
}: SelectKeysProps) {
  const form = useFormContext();

  const { fields, remove, append } = useFieldArray({
    name: name,
    control: form.control,
  });

  return (
    <section className="space-y-2">
      <DynamicFormHeader
        label={label}
        tooltip={tooltip}
        onClick={() => append({ [keyField]: '', [valueField]: '' })}
      ></DynamicFormHeader>
      <div className="space-y-5">
        {fields.map((field, index) => {
          const keyFieldAlias = `${name}.${index}.${keyField}`;
          const valueFieldAlias = `${name}.${index}.${valueField}`;

          return (
            <div key={field.id} className="flex items-center gap-2">
              <RAGFlowFormItem name={keyFieldAlias} className="flex-1">
                <KeyInput></KeyInput>
              </RAGFlowFormItem>
              <Separator className="w-2" />
              <RAGFlowFormItem name={valueFieldAlias} className="flex-1">
                <PromptEditor showToolbar={false} multiLine={false} />
              </RAGFlowFormItem>
              <Button variant={'ghost'} onClick={() => remove(index)}>
                <X />
              </Button>
            </div>
          );
        })}
      </div>
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/data-operations-form/updates.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): Updates
**Imports** (9): @/components/key-input, @/components/ragflow-form, @/components/ui/button, @/components/ui/separator, lucide-react, react, react-hook-form, ../components/dynamic-fom-header, ../components/prompt-editor

## Detailed Component Breakdown

### Component/Function: `Updates`


## Dependencies & Imports

- `../components/dynamic-fom-header`
- `../components/prompt-editor`
- `@/components/key-input`
- `@/components/ragflow-form`
- `@/components/ui/button`
- `@/components/ui/separator`
- `lucide-react`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/data-operations-form/updates.tsx`, `web/src/pages/agent/form/data-operations-form/updates.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [updates.tsx_kw.md](./updates.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.098318*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
