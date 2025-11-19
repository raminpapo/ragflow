# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/keyword-extract-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,278 bytes (1.25 KB)
- **Lines**: 49
- **Words**: 97
- **Characters**: 1,278
- **Last Modified**: 2025-11-19T02:13:24.621586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/keyword-extract-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): KeywordExtractForm
**Imports** (5): @/components/llm-select/next, @/components/top-n-item, react-i18next, ../../interface, ../components/next-dynamic-input-variable

## Detailed Component Breakdown

### Component/Function: `KeywordExtractForm`


## Dependencies & Imports

- `../../interface`
- `../components/next-dynamic-input-variable`
- `@/components/llm-select/next`
- `@/components/top-n-item`
- `react-i18next`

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

- Potential test files: `web/src/pages/agent/form/keyword-extract-form/index.tsx`, `web/src/pages/agent/form/keyword-extract-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.196205*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
