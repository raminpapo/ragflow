# File Documentation: dynamic-prompt.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/agent-form/dynamic-prompt.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,704 bytes (2.64 KB)
- **Lines**: 94
- **Words**: 197
- **Characters**: 2,704
- **Last Modified**: 2025-11-19T02:13:24.586586
- **Extension**: `.tsx`

## Original Source

```tsx
import { BlockButton, Button } from '@/components/ui/button';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { RAGFlowSelect } from '@/components/ui/select';
import { X } from 'lucide-react';
import { memo } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { PromptRole } from '../../constant';
import { PromptEditor } from '../components/prompt-editor';

const options = [
  { label: 'User', value: PromptRole.User },
  { label: 'Assistant', value: PromptRole.Assistant },
];

const DynamicPrompt = () => {
  const { t } = useTranslation();
  const form = useFormContext();
  const name = 'prompts';

  const { fields, append, remove } = useFieldArray({
    name: name,
    control: form.control,
  });

  return (
    <FormItem>
      <FormLabel tooltip={t('flow.msgTip')}>{t('flow.msg')}</FormLabel>
      <div className="space-y-4">
        {fields.map((field, index) => (
          <div key={field.id} className="flex">
            <div className="space-y-2 flex-1">
              <FormField
                control={form.control}
                name={`${name}.${index}.role`}
                render={({ field }) => (
                  <FormItem className="w-1/3">
                    <FormLabel />
                    <FormControl>
                      <RAGFlowSelect
                        {...field}
                        options={options}
                      ></RAGFlowSelect>
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />

              <FormField
                control={form.control}
                name={`${name}.${index}.content`}
                render={({ field }) => (
                  <FormItem className="flex-1">
                    <FormControl>
                      <section>
                        <PromptEditor
                          {...field}
                          showToolbar={false}
                        ></PromptEditor>
                      </section>
                    </FormControl>
                  </FormItem>
                )}
              />
            </div>
            <Button
              type="button"
              variant={'ghost'}
              onClick={() => remove(index)}
            >
              <X />
            </Button>
          </div>
        ))}
      </div>
      <FormMessage />
      <BlockButton
        onClick={() => append({ content: '', role: PromptRole.User })}
      >
        Add
      </BlockButton>
    </FormItem>
  );
};

export default memo(DynamicPrompt);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/agent-form/dynamic-prompt.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (8): @/components/ui/button, @/components/ui/select, lucide-react, react, react-hook-form, react-i18next, ../../constant, ../components/prompt-editor

## Detailed Component Breakdown

### Component/Function: `DynamicPrompt`


## Dependencies & Imports

- `../../constant`
- `../components/prompt-editor`
- `@/components/ui/button`
- `@/components/ui/select`
- `lucide-react`
- `react-hook-form`
- `react-i18next`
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

- Potential test files: `web/src/pages/agent/form/agent-form/dynamic-prompt.tsx`, `web/src/pages/agent/form/agent-form/dynamic-prompt.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [dynamic-prompt.tsx_kw.md](./dynamic-prompt.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.869406*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
