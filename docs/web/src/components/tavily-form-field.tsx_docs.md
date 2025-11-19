# Documentation: tavily-form-field.tsx

**Path**: `web/src/components/tavily-form-field.tsx`  
**Lines**: 52  
**Size**: 1224 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext } from 'react-hook-form';
import PasswordInput from './originui/password-input';
import {
  FormControl,
  FormDescription,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from './ui/form';

interface IProps {
  name?: string;
}

export function TavilyFormField({
  name = 'prompt_config.tavily_api_key',
}: IProps) {
  const form = useFormContext();
  const { t } = useTranslate('chat');

  return (
    <FormField
      control={form.control}
      name={name}
      render={({ field }) => (
        <FormItem>
          <FormLabel tooltip={t('tavilyApiKeyTip')}>Tavily API Key</FormLabel>
          <FormControl>
            <PasswordInput
              {...field}
              placeholder={t('tavilyApiKeyMessage')}
              autoComplete="new-password"
            ></PasswordInput>
          </FormControl>
          <FormDescription>
            <a
              href="https://app.tavily.com/home"
              target={'_blank'}
              rel="noreferrer"
            >
              {t('tavilyApiKeyHelp')}
            </a>
          </FormDescription>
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
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext } from 'react-hook-form';
import PasswordInput from './originui/password-input';
import {
```

**Interfaces** (1): IProps

**Functions/Constants** (2): TavilyFormField, form


## Detailed Component Walkthrough

### `TavilyFormField`
**Type**: Function/Component
**Parameters**: `{
  name = 'prompt_config.tavily_api_key',
}: IProps`


## Dependencies and Relationships

**External Dependencies** (2): @/hooks/common-hooks, react-hook-form
**Relative Imports** (1): ./originui/password-input

**Related Files in `web/src/components/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_tavily-form-field.tsx`, `tavily-form-field_test.tsx`