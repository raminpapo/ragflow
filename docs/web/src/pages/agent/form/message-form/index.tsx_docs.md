# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/message-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,462 bytes (4.36 KB)
- **Lines**: 141
- **Words**: 312
- **Characters**: 4,462
- **Last Modified**: 2025-11-19T02:13:24.622586
- **Extension**: `.tsx`

## Original Source

```tsx
import { FormContainer } from '@/components/form-container';
import { BlockButton, Button } from '@/components/ui/button';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { RAGFlowSelect } from '@/components/ui/select';
import { zodResolver } from '@hookform/resolvers/zod';
import { X } from 'lucide-react';
import { memo } from 'react';
import { useFieldArray, useForm } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import { ExportFileType } from '../../constant';
import { INextOperatorForm } from '../../interface';
import { FormWrapper } from '../components/form-wrapper';
import { PromptEditor } from '../components/prompt-editor';
import { useValues } from './use-values';
import { useWatchFormChange } from './use-watch-change';

function MessageForm({ node }: INextOperatorForm) {
  const { t } = useTranslation();

  const values = useValues(node);

  const FormSchema = z.object({
    content: z
      .array(
        z.object({
          value: z.string(),
        }),
      )
      .optional(),
    output_format: z.string().optional(),
  });

  const form = useForm({
    defaultValues: {
      ...values,
      output_format: values.output_format,
    },
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(node?.id, form);

  const { fields, append, remove } = useFieldArray({
    name: 'content',
    control: form.control,
  });

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <FormItem>
            <FormLabel tooltip={t('flow.downloadFileTypeTip')}>
              {t('flow.downloadFileType')}
            </FormLabel>
            <FormField
              control={form.control}
              name={`output_format`}
              render={({ field }) => (
                <FormItem className="flex-1">
                  <FormControl>
                    <RAGFlowSelect
                      options={Object.keys(ExportFileType).map(
                        (key: string) => {
                          return {
                            value:
                              ExportFileType[
                                key as keyof typeof ExportFileType
                              ],
                            label: key,
                          };
                        },
                      )}
                      {...field}
                      onValueChange={field.onChange}
                      placeholder={t('common.selectPlaceholder')}
                      allowClear
                    ></RAGFlowSelect>
                  </FormControl>
                </FormItem>
              )}
            />
          </FormItem>
        </FormContainer>
        <FormContainer>
          <FormItem>
            <FormLabel tooltip={t('flow.msgTip')}>{t('flow.msg')}</FormLabel>
            <div className="space-y-4">
              {fields.map((field, index) => (
                <div key={field.id} className="flex items-start gap-2">
                  <FormField
                    control={form.control}
                    name={`content.${index}.value`}
                    render={({ field }) => (
                      <FormItem className="flex-1">
                        <FormControl>
                          <PromptEditor
                            {...field}
                            placeholder={t('flow.messagePlaceholder')}
                          ></PromptEditor>
                        </FormControl>
                      </FormItem>
                    )}
                  />
                  {fields.length > 1 && (
                    <Button
                      type="button"
                      variant={'ghost'}
                      onClick={() => remove(index)}
                    >
                      <X />
                    </Button>
                  )}
                </div>
              ))}

              <BlockButton
                type="button"
                onClick={() => append({ value: '' })} // "" will cause the inability to add, refer to: https://github.com/orgs/react-hook-form/discussions/8485#discussioncomment-2961861
              >
                {t('flow.addMessage')}
              </BlockButton>
            </div>
            <FormMessage />
          </FormItem>
        </FormContainer>
      </FormWrapper>
    </Form>
  );
}

export default memo(MessageForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/message-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): memo
**Imports** (15): @/components/form-container, @/components/ui/button, @/components/ui/select, @hookform/resolvers/zod, lucide-react, react, react-hook-form, react-i18next, zod, ../../constant, ../../interface, ../components/form-wrapper, ../components/prompt-editor, ./use-values, ./use-watch-change

## Detailed Component Breakdown

### Component/Function: `MessageForm`

### Component/Function: `FormSchema`


## Dependencies & Imports

- `../../constant`
- `../../interface`
- `../components/form-wrapper`
- `../components/prompt-editor`
- `./use-values`
- `./use-watch-change`
- `@/components/form-container`
- `@/components/ui/button`
- `@/components/ui/select`
- `@hookform/resolvers/zod`
- `lucide-react`
- `react-hook-form`
- `react-i18next`
- `react`
- `zod`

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

- Potential test files: `web/src/pages/agent/form/message-form/index.tsx`, `web/src/pages/agent/form/message-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.203025*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
