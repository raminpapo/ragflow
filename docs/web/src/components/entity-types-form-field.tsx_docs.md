# Documentation: entity-types-form-field.tsx

**Path**: `web/src/components/entity-types-form-field.tsx`  
**Lines**: 48  
**Size**: 1266 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (4 total):
```typescript
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext } from 'react-hook-form';
import EditTag from './edit-tag';
import {
```

**Type Definitions** (1): EntityTypesFormFieldProps

**Functions/Constants** (2): EntityTypesFormField, form


## Detailed Component Walkthrough

### `EntityTypesFormField`
**Type**: Function/Component
**Parameters**: `{
  name = 'parser_config.entity_types',
}: EntityTypesFormFieldProps`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, react-hook-form
**Relative Imports** (1): ./edit-tag

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_entity-types-form-field.tsx`, `entity-types-form-field_test.tsx`