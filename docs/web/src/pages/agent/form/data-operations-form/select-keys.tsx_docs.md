# Documentation: select-keys.tsx

**Path**: `web/src/pages/agent/form/data-operations-form/select-keys.tsx`  
**Lines**: 48  
**Size**: 1445 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (7 total):
```typescript
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Button } from '@/components/ui/button';
import { X } from 'lucide-react';
import { ReactNode } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { DynamicFormHeader } from '../components/dynamic-fom-header';
import { PromptEditor } from '../components/prompt-editor';
```

**Type Definitions** (1): SelectKeysProps

**Functions/Constants** (3): SelectKeys, form, nameField


## Detailed Component Walkthrough

### `SelectKeys`
**Type**: Function/Component
**Parameters**: `{ name, label, tooltip }: SelectKeysProps`


## Dependencies and Relationships

**External Dependencies** (5): @/components/ragflow-form, @/components/ui/button, lucide-react, react, react-hook-form
**Relative Imports** (2): ../components/dynamic-fom-header, ../components/prompt-editor

**Related Files in `web/src/pages/agent/form/data-operations-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_select-keys.tsx`, `select-keys_test.tsx`