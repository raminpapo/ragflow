# File Documentation: dynamic-variable.tsx

## File Metadata
- **Path**: `web/src/pages/next-chats/chat/app-settings/dynamic-variable.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,054 bytes (2.98 KB)
- **Lines**: 95
- **Words**: 259
- **Characters**: 3,054
- **Last Modified**: 2025-11-19T02:13:24.780588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { BlurInput } from '@/components/ui/input';
import { Separator } from '@/components/ui/separator';
import { Switch } from '@/components/ui/switch';
import { Plus, X } from 'lucide-react';
import { useCallback } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';

export function DynamicVariableForm() {
  const { t } = useTranslation();
  const form = useFormContext();
  const name = 'prompt_config.parameters';

  const { fields, remove, append } = useFieldArray({
    name,
    control: form.control,
  });

  const add = useCallback(() => {
    append({
      key: undefined,
      optional: false,
    });
  }, [append]);

  return (
    <section className="flex flex-col gap-2">
      <div className="flex items-center justify-between">
        <FormLabel tooltip={t('chat.variableTip')}>
          {t('chat.variable')}
        </FormLabel>
        <Button variant={'ghost'} type="button" onClick={add}>
          <Plus />
        </Button>
      </div>
      <div className="flex gap-2 pr-12 text-text-secondary text-xs">
        <span className="flex-1">{t('chat.key')}</span>
        <span className="w-3"></span>
        <span className="flex-1">{t('chat.optional')}</span>
      </div>
      <div className="space-y-5">
        {fields.map((field, index) => {
          const typeField = `${name}.${index}.key`;
          return (
            <div key={field.id} className="flex w-full items-center gap-2">
              <FormField
                control={form.control}
                name={typeField}
                render={({ field }) => (
                  <FormItem className="flex-1 overflow-hidden">
                    <FormControl>
                      <BlurInput
                        {...field}
                        placeholder={t('common.pleaseInput')}
                      ></BlurInput>
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />
              <Separator className="w-3 text-text-secondary" />
              <FormField
                control={form.control}
                name={`${name}.${index}.optional`}
                render={({ field }) => (
                  <FormItem className="flex-1 overflow-hidden">
                    <FormControl>
                      <Switch
                        checked={field.value}
                        onCheckedChange={field.onChange}
                      ></Switch>
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />
              <Button variant={'ghost'} onClick={() => remove(index)}>
                <X className="text-text-sub-title-invert " />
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

This is a TypeScript React Component located at `web/src/pages/next-chats/chat/app-settings/dynamic-variable.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): DynamicVariableForm
**Imports** (8): @/components/ui/button, @/components/ui/input, @/components/ui/separator, @/components/ui/switch, lucide-react, react, react-hook-form, react-i18next

## Detailed Component Breakdown

### Component/Function: `DynamicVariableForm`


## Dependencies & Imports

- `@/components/ui/button`
- `@/components/ui/input`
- `@/components/ui/separator`
- `@/components/ui/switch`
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

- Potential test files: `web/src/pages/next-chats/chat/app-settings/dynamic-variable.tsx`, `web/src/pages/next-chats/chat/app-settings/dynamic-variable.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [dynamic-variable.tsx_kw.md](./dynamic-variable.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.770245*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
