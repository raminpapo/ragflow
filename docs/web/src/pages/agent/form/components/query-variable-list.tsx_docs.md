# Documentation: query-variable-list.tsx

**Path**: `web/src/pages/agent/form/components/query-variable-list.tsx`  
**Lines**: 53  
**Size**: 1507 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { Button } from '@/components/ui/button';
import { X } from 'lucide-react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { JsonSchemaDataType } from '../../constant';
import { DynamicFormHeader, FormListHeaderProps } from './dynamic-fom-header';
import { QueryVariable } from './query-variable';

type QueryVariableListProps = {
  types?: JsonSchemaDataType[];
} & FormListHeaderProps;
export function QueryVariableList({
  types,
  label,
  tooltip,
}: QueryVariableListProps) {
  const form = useFormContext();
  const name = 'query';

  const { fields, remove, append } = useFieldArray({
    name: name,
    control: form.control,
  });

  return (
    <section className="space-y-2">
      <DynamicFormHeader
        label={label}
        tooltip={tooltip}
        onClick={() => append({ input: '' })}
      ></DynamicFormHeader>
      <div className="space-y-5">
        {fields.map((field, index) => {
          const nameField = `${name}.${index}.input`;

          return (
            <div key={field.id} className="flex items-center gap-2">
              <QueryVariable
                name={nameField}
                hideLabel
                className="flex-1"
                types={types}
              ></QueryVariable>
              <Button variant={'ghost'} onClick={() => remove(index)}>
                <X className="text-text-sub-title-invert " />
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

**Imports** (6 total):
```typescript
import { Button } from '@/components/ui/button';
import { X } from 'lucide-react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { JsonSchemaDataType } from '../../constant';
import { DynamicFormHeader, FormListHeaderProps } from './dynamic-fom-header';
import { QueryVariable } from './query-variable';
```

**Type Definitions** (1): QueryVariableListProps

**Functions/Constants** (4): QueryVariableList, form, name, nameField


## Detailed Component Walkthrough

### `QueryVariableList`
**Type**: Function/Component
**Parameters**: `{
  types,
  label,
  tooltip,
}: QueryVariableListProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/ui/button, lucide-react, react-hook-form
**Relative Imports** (3): ../../constant, ./dynamic-fom-header, ./query-variable

**Related Files in `web/src/pages/agent/form/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_query-variable-list.tsx`, `query-variable-list_test.tsx`