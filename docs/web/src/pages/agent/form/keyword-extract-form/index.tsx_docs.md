# Documentation: index.tsx

**Path**: `web/src/pages/agent/form/keyword-extract-form/index.tsx`  
**Lines**: 49  
**Size**: 1278 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { NextLLMSelect } from '@/components/llm-select/next';
import { TopNFormField } from '@/components/top-n-item';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { useTranslation } from 'react-i18next';
import { INextOperatorForm } from '../../interface';
import { DynamicInputVariable } from '../components/next-dynamic-input-variable';

const KeywordExtractForm = ({ form, node }: INextOperatorForm) => {
  const { t } = useTranslation();

  return (
    <Form {...form}>
      <form
        className="space-y-6"
        onSubmit={(e) => {
          e.preventDefault();
        }}
      >
        <DynamicInputVariable node={node}></DynamicInputVariable>
        <FormField
          control={form.control}
          name="llm_id"
          render={({ field }) => (
            <FormItem>
              <FormLabel tooltip={t('chat.modelTip')}>
                {t('chat.model')}
              </FormLabel>
              <FormControl>
                <NextLLMSelect {...field} />
              </FormControl>
              <FormMessage />
            </FormItem>
          )}
        />
        <TopNFormField></TopNFormField>
      </form>
    </Form>
  );
};

export default KeywordExtractForm;

```

## Overview

**Imports** (6 total):
```typescript
import { NextLLMSelect } from '@/components/llm-select/next';
import { TopNFormField } from '@/components/top-n-item';
import {
import { useTranslation } from 'react-i18next';
import { INextOperatorForm } from '../../interface';
import { DynamicInputVariable } from '../components/next-dynamic-input-variable';
```

**Functions/Constants** (1): KeywordExtractForm


## Detailed Component Walkthrough

### `KeywordExtractForm`
**Type**: Function/Component
**Parameters**: `{ form, node }: INextOperatorForm`


## Dependencies and Relationships

**External Dependencies** (3): @/components/llm-select/next, @/components/top-n-item, react-i18next
**Relative Imports** (2): ../../interface, ../components/next-dynamic-input-variable

**Related Files in `web/src/pages/agent/form/keyword-extract-form/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`