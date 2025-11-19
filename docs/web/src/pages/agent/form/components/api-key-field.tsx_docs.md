# Documentation: api-key-field.tsx

**Path**: `web/src/pages/agent/form/components/api-key-field.tsx`  
**Lines**: 33  
**Size**: 767 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { t } from 'i18next';
import { useFormContext } from 'react-hook-form';

interface IApiKeyFieldProps {
  placeholder?: string;
}
export function ApiKeyField({ placeholder }: IApiKeyFieldProps) {
  const form = useFormContext();
  return (
    <FormField
      control={form.control}
      name="api_key"
      render={({ field }) => (
        <FormItem>
          <FormLabel>{t('flow.apiKey')}</FormLabel>
          <FormControl>
            <Input type="password" {...field} placeholder={placeholder}></Input>
          </FormControl>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

```

## Overview

**Imports** (4 total):
```typescript
import {
import { Input } from '@/components/ui/input';
import { t } from 'i18next';
import { useFormContext } from 'react-hook-form';
```

**Interfaces** (1): IApiKeyFieldProps

**Functions/Constants** (2): ApiKeyField, form


## Detailed Component Walkthrough

### `ApiKeyField`
**Type**: Function/Component
**Parameters**: `{ placeholder }: IApiKeyFieldProps`


## Dependencies and Relationships

**External Dependencies** (3): @/components/ui/input, i18next, react-hook-form

**Related Files in `web/src/pages/agent/form/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_api-key-field.tsx`, `api-key-field_test.tsx`