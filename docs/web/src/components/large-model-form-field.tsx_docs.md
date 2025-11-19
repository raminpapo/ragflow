# File Documentation: large-model-form-field.tsx

## File Metadata
- **Path**: `web/src/components/large-model-form-field.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,434 bytes (3.35 KB)
- **Lines**: 129
- **Words**: 216
- **Characters**: 3,434
- **Last Modified**: 2025-11-19T02:13:24.432584
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  DropdownMenu,
  DropdownMenuContent,
  DropdownMenuItem,
  DropdownMenuTrigger,
} from '@/components/ui/dropdown-menu';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { LlmModelType } from '@/constants/knowledge';
import { t } from 'i18next';
import { Funnel } from 'lucide-react';
import { useFormContext, useWatch } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import { NextInnerLLMSelectProps, NextLLMSelect } from './llm-select/next';
import { Button } from './ui/button';

const ModelTypes = [
  {
    title: t('flow.allModels'),
    value: 'all',
  },
  {
    title: t('flow.textOnlyModels'),
    value: LlmModelType.Chat,
  },
  {
    title: t('flow.multimodalModels'),
    value: LlmModelType.Image2text,
  },
];

export const LargeModelFilterFormSchema = {
  llm_filter: z.string().optional(),
};

type LargeModelFormFieldProps = Pick<
  NextInnerLLMSelectProps,
  'showSpeech2TextModel'
>;
export function LargeModelFormField({
  showSpeech2TextModel: showTTSModel,
}: LargeModelFormFieldProps) {
  const form = useFormContext();
  const { t } = useTranslation();
  const filter = useWatch({ control: form.control, name: 'llm_filter' });

  return (
    <>
      <FormField
        control={form.control}
        name="llm_id"
        render={({ field }) => (
          <FormItem>
            <FormLabel tooltip={t('chat.modelTip')}>
              {t('chat.model')}
            </FormLabel>
            <section className="flex gap-2.5">
              <FormField
                control={form.control}
                name="llm_filter"
                render={({ field }) => (
                  <FormItem>
                    <FormControl>
                      <DropdownMenu>
                        <DropdownMenuTrigger>
                          <Button variant={'ghost'}>
                            <Funnel className="text-text-disabled" />
                          </Button>
                        </DropdownMenuTrigger>
                        <DropdownMenuContent>
                          {ModelTypes.map((x) => (
                            <DropdownMenuItem
                              key={x.value}
                              onClick={() => {
                                field.onChange(x.value);
                              }}
                            >
                              {x.title}
                            </DropdownMenuItem>
                          ))}
                        </DropdownMenuContent>
                      </DropdownMenu>
                    </FormControl>
                  </FormItem>
                )}
              />

              <FormControl>
                <NextLLMSelect
                  {...field}
                  filter={filter}
                  showSpeech2TextModel={showTTSModel}
                />
              </FormControl>
            </section>

            <FormMessage />
          </FormItem>
        )}
      />
    </>
  );
}

export function LargeModelFormFieldWithoutFilter() {
  const form = useFormContext();

  return (
    <FormField
      control={form.control}
      name="llm_id"
      render={({ field }) => (
        <FormItem>
          <FormControl>
            <NextLLMSelect {...field} />
          </FormControl>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/large-model-form-field.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): LargeModelFilterFormSchema, LargeModelFormField, LargeModelFormFieldWithoutFilter
**Imports** (8): @/constants/knowledge, i18next, lucide-react, react-hook-form, react-i18next, zod, ./llm-select/next, ./ui/button

## Detailed Component Breakdown

### Component/Function: `ModelTypes`

### Component/Function: `LargeModelFilterFormSchema`

### Component/Function: `LargeModelFormField`

### Component/Function: `LargeModelFormFieldWithoutFilter`


## Dependencies & Imports

- `./llm-select/next`
- `./ui/button`
- `@/constants/knowledge`
- `i18next`
- `lucide-react`
- `react-hook-form`
- `react-i18next`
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

- Potential test files: `web/src/components/large-model-form-field.tsx`, `web/src/components/large-model-form-field.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [large-model-form-field.tsx_kw.md](./large-model-form-field.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.220550*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
