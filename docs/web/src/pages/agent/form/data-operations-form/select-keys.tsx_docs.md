# File Documentation: select-keys.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/data-operations-form/select-keys.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,445 bytes (1.41 KB)
- **Lines**: 48
- **Words**: 132
- **Characters**: 1,445
- **Last Modified**: 2025-11-19T02:13:24.608586
- **Extension**: `.tsx`

## Original Source

```tsx
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Button } from '@/components/ui/button';
import { X } from 'lucide-react';
import { ReactNode } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { DynamicFormHeader } from '../components/dynamic-fom-header';
import { PromptEditor } from '../components/prompt-editor';

type SelectKeysProps = {
  name: string;
  label: ReactNode;
  tooltip?: string;
};
export function SelectKeys({ name, label, tooltip }: SelectKeysProps) {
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
        onClick={() => append({ name: '' })}
      ></DynamicFormHeader>
      <div className="space-y-5">
        {fields.map((field, index) => {
          const nameField = `${name}.${index}.name`;

          return (
            <div key={field.id} className="flex items-center gap-2">
              <RAGFlowFormItem name={nameField} className="flex-1">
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

This is a TypeScript React Component located at `web/src/pages/agent/form/data-operations-form/select-keys.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): SelectKeys
**Imports** (7): @/components/ragflow-form, @/components/ui/button, lucide-react, react, react-hook-form, ../components/dynamic-fom-header, ../components/prompt-editor

## Detailed Component Breakdown

### Component/Function: `SelectKeys`


## Dependencies & Imports

- `../components/dynamic-fom-header`
- `../components/prompt-editor`
- `@/components/ragflow-form`
- `@/components/ui/button`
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

- Potential test files: `web/src/pages/agent/form/data-operations-form/select-keys.tsx`, `web/src/pages/agent/form/data-operations-form/select-keys.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [select-keys.tsx_kw.md](./select-keys.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.093732*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
