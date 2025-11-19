# File Documentation: query-variable-list.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/components/query-variable-list.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,507 bytes (1.47 KB)
- **Lines**: 53
- **Words**: 129
- **Characters**: 1,507
- **Last Modified**: 2025-11-19T02:13:24.605586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/components/query-variable-list.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): QueryVariableList
**Imports** (6): @/components/ui/button, lucide-react, react-hook-form, ../../constant, ./dynamic-fom-header, ./query-variable

## Detailed Component Breakdown

### Component/Function: `QueryVariableList`


## Dependencies & Imports

- `../../constant`
- `./dynamic-fom-header`
- `./query-variable`
- `@/components/ui/button`
- `lucide-react`
- `react-hook-form`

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

- Potential test files: `web/src/pages/agent/form/components/query-variable-list.tsx`, `web/src/pages/agent/form/components/query-variable-list.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [query-variable-list.tsx_kw.md](./query-variable-list.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.064849*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
