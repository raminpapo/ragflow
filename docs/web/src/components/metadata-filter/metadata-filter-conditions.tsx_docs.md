# File Documentation: metadata-filter-conditions.tsx

## File Metadata
- **Path**: `web/src/components/metadata-filter/metadata-filter-conditions.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,916 bytes (4.80 KB)
- **Lines**: 150
- **Words**: 352
- **Characters**: 4,916
- **Last Modified**: 2025-11-19T02:13:24.444584
- **Extension**: `.tsx`

## Original Source

```tsx
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { Button } from '@/components/ui/button';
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
import { Input } from '@/components/ui/input';
import { Separator } from '@/components/ui/separator';
import { SwitchOperatorOptions } from '@/constants/agent';
import { useBuildSwitchOperatorOptions } from '@/hooks/logic-hooks/use-build-operator-options';
import { useFetchKnowledgeMetadata } from '@/hooks/use-knowledge-request';
import { PromptEditor } from '@/pages/agent/form/components/prompt-editor';
import { Plus, X } from 'lucide-react';
import { useCallback } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';

export function MetadataFilterConditions({
  kbIds,
  prefix = '',
  canReference,
}: {
  kbIds: string[];
  prefix?: string;
  canReference?: boolean;
}) {
  const { t } = useTranslation();
  const form = useFormContext();
  const name = prefix + 'meta_data_filter.manual';
  const metadata = useFetchKnowledgeMetadata(kbIds);

  const switchOperatorOptions = useBuildSwitchOperatorOptions();

  const { fields, remove, append } = useFieldArray({
    name,
    control: form.control,
  });

  const add = useCallback(
    (key: string) => () => {
      append({
        key,
        value: '',
        op: SwitchOperatorOptions[0].value,
      });
    },
    [append],
  );

  return (
    <section className="flex flex-col gap-2">
      <div className="flex items-center justify-between">
        <FormLabel>{t('chat.conditions')}</FormLabel>
        <DropdownMenu>
          <DropdownMenuTrigger>
            <Button variant={'ghost'} type="button">
              <Plus />
            </Button>
          </DropdownMenuTrigger>
          <DropdownMenuContent className="max-h-[300px] !overflow-y-auto scrollbar-auto">
            {Object.keys(metadata.data).map((key, idx) => {
              return (
                <DropdownMenuItem key={idx} onClick={add(key)}>
                  {key}
                </DropdownMenuItem>
              );
            })}
          </DropdownMenuContent>
        </DropdownMenu>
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
                      <Input
                        {...field}
                        placeholder={t('common.pleaseInput')}
                      ></Input>
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />
              <Separator className="w-3 text-text-secondary" />
              <FormField
                control={form.control}
                name={`${name}.${index}.op`}
                render={({ field }) => (
                  <FormItem className="flex-1 overflow-hidden">
                    <FormControl>
                      <SelectWithSearch
                        {...field}
                        options={switchOperatorOptions}
                      ></SelectWithSearch>
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />
              <Separator className="w-3 text-text-secondary" />
              <FormField
                control={form.control}
                name={`${name}.${index}.value`}
                render={({ field }) => (
                  <FormItem className="flex-1 overflow-hidden">
                    <FormControl>
                      {canReference ? (
                        <PromptEditor
                          {...field}
                          multiLine={false}
                          showToolbar={false}
                        ></PromptEditor>
                      ) : (
                        <Input
                          placeholder={t('common.pleaseInput')}
                          {...field}
                        />
                      )}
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

This is a TypeScript React Component located at `web/src/components/metadata-filter/metadata-filter-conditions.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MetadataFilterConditions
**Imports** (12): @/components/originui/select-with-search, @/components/ui/button, @/components/ui/input, @/components/ui/separator, @/constants/agent, @/hooks/logic-hooks/use-build-operator-options, @/hooks/use-knowledge-request, @/pages/agent/form/components/prompt-editor, lucide-react, react, react-hook-form, react-i18next

## Detailed Component Breakdown

### Component/Function: `MetadataFilterConditions`


## Dependencies & Imports

- `@/components/originui/select-with-search`
- `@/components/ui/button`
- `@/components/ui/input`
- `@/components/ui/separator`
- `@/constants/agent`
- `@/hooks/logic-hooks/use-build-operator-options`
- `@/hooks/use-knowledge-request`
- `@/pages/agent/form/components/prompt-editor`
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

- Potential test files: `web/src/components/metadata-filter/metadata-filter-conditions.tsx`, `web/src/components/metadata-filter/metadata-filter-conditions.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

19 keywords identified. See [metadata-filter-conditions.tsx_kw.md](./metadata-filter-conditions.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.318032*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
