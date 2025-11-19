# File Documentation: filter-values.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/data-operations-form/filter-values.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,710 bytes (2.65 KB)
- **Lines**: 83
- **Words**: 222
- **Characters**: 2,710
- **Last Modified**: 2025-11-19T02:13:24.608586
- **Extension**: `.tsx`

## Original Source

```tsx
import { KeyInput } from '@/components/key-input';
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Button } from '@/components/ui/button';
import { Separator } from '@/components/ui/separator';
import { useBuildSwitchOperatorOptions } from '@/hooks/logic-hooks/use-build-operator-options';
import { X } from 'lucide-react';
import { ReactNode } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { DataOperationsOperatorOptions } from '../../constant';
import { DynamicFormHeader } from '../components/dynamic-fom-header';
import { PromptEditor } from '../components/prompt-editor';

type SelectKeysProps = {
  name: string;
  label: ReactNode;
  tooltip?: string;
  keyField?: string;
  valueField?: string;
  operatorField?: string;
};
export function FilterValues({
  name,
  label,
  tooltip,
  keyField = 'key',
  valueField = 'value',
  operatorField = 'operator',
}: SelectKeysProps) {
  const form = useFormContext();

  const { fields, remove, append } = useFieldArray({
    name: name,
    control: form.control,
  });

  const operatorOptions = useBuildSwitchOperatorOptions(
    DataOperationsOperatorOptions,
  );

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
          const operatorFieldAlias = `${name}.${index}.${operatorField}`;

          return (
            <div key={field.id} className="flex items-center gap-2">
              <RAGFlowFormItem name={keyFieldAlias} className="flex-1">
                <KeyInput></KeyInput>
              </RAGFlowFormItem>
              <Separator className="w-2" />

              <RAGFlowFormItem name={operatorFieldAlias} className="flex-1">
                <SelectWithSearch
                  {...field}
                  options={operatorOptions}
                ></SelectWithSearch>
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

This is a TypeScript React Component located at `web/src/pages/agent/form/data-operations-form/filter-values.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): FilterValues
**Imports** (12): @/components/key-input, @/components/originui/select-with-search, @/components/ragflow-form, @/components/ui/button, @/components/ui/separator, @/hooks/logic-hooks/use-build-operator-options, lucide-react, react, react-hook-form, ../../constant, ../components/dynamic-fom-header, ../components/prompt-editor

## Detailed Component Breakdown

### Component/Function: `FilterValues`


## Dependencies & Imports

- `../../constant`
- `../components/dynamic-fom-header`
- `../components/prompt-editor`
- `@/components/key-input`
- `@/components/originui/select-with-search`
- `@/components/ragflow-form`
- `@/components/ui/button`
- `@/components/ui/separator`
- `@/hooks/logic-hooks/use-build-operator-options`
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

- Potential test files: `web/src/pages/agent/form/data-operations-form/filter-values.tsx`, `web/src/pages/agent/form/data-operations-form/filter-values.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [filter-values.tsx_kw.md](./filter-values.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.085837*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
