# File Documentation: entity-types-form-field.tsx

## File Metadata
- **Path**: `web/src/components/entity-types-form-field.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,266 bytes (1.24 KB)
- **Lines**: 48
- **Words**: 110
- **Characters**: 1,266
- **Last Modified**: 2025-11-19T02:13:24.405584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext } from 'react-hook-form';
import EditTag from './edit-tag';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from './ui/form';

type EntityTypesFormFieldProps = {
  name?: string;
};
export function EntityTypesFormField({
  name = 'parser_config.entity_types',
}: EntityTypesFormFieldProps) {
  const { t } = useTranslate('knowledgeConfiguration');
  const form = useFormContext();

  return (
    <FormField
      control={form.control}
      name={name}
      render={({ field }) => {
        return (
          <FormItem className=" items-center space-y-0 ">
            <div className="flex items-center">
              <FormLabel className="text-sm whitespace-nowrap w-1/4">
                <span className="text-red-600">*</span> {t('entityTypes')}
              </FormLabel>
              <div className="w-3/4">
                <FormControl>
                  <EditTag {...field}></EditTag>
                </FormControl>
              </div>
            </div>
            <div className="flex pt-1">
              <div className="w-1/4"></div>
              <FormMessage />
            </div>
          </FormItem>
        );
      }}
    />
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/entity-types-form-field.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): EntityTypesFormField
**Imports** (3): @/hooks/common-hooks, react-hook-form, ./edit-tag

## Detailed Component Breakdown

### Component/Function: `EntityTypesFormField`


## Dependencies & Imports

- `./edit-tag`
- `@/hooks/common-hooks`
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

- Potential test files: `web/src/components/entity-types-form-field.tsx`, `web/src/components/entity-types-form-field.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [entity-types-form-field.tsx_kw.md](./entity-types-form-field.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.007359*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
