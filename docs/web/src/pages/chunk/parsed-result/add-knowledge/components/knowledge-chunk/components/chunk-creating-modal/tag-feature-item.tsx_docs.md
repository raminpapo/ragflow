# File Documentation: tag-feature-item.tsx

## File Metadata
- **Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,767 bytes (4.66 KB)
- **Lines**: 137
- **Words**: 335
- **Characters**: 4,767
- **Last Modified**: 2025-11-19T02:13:24.700587
- **Extension**: `.tsx`

## Original Source

```tsx
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { Button } from '@/components/ui/button';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { NumberInput } from '@/components/ui/input';
import { useFetchTagListByKnowledgeIds } from '@/hooks/knowledge-hooks';
import { useFetchKnowledgeBaseConfiguration } from '@/hooks/use-knowledge-request';
import { CircleMinus, Plus } from 'lucide-react';
import { useCallback, useEffect, useMemo } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { FormListItem } from '../../utils';

const FieldKey = 'tag_feas';

export const TagFeatureItem = () => {
  const { t } = useTranslation();
  const { setKnowledgeIds, list } = useFetchTagListByKnowledgeIds();
  const { data: knowledgeConfiguration } = useFetchKnowledgeBaseConfiguration();
  const form = useFormContext();
  const tagKnowledgeIds = useMemo(() => {
    return knowledgeConfiguration?.parser_config?.tag_kb_ids ?? [];
  }, [knowledgeConfiguration?.parser_config?.tag_kb_ids]);

  const options = useMemo(() => {
    return list.map((x) => ({
      value: x[0],
      label: x[0],
    }));
  }, [list]);

  const filterOptions = useCallback(
    (index: number) => {
      const tags: FormListItem[] = form.getValues(FieldKey) ?? [];

      // Exclude it's own current data
      const list = tags
        .filter((x, idx) => x && index !== idx)
        .map((x) => x.tag);
      // Exclude the selected data from other options from one's own options.
      const resultList = options.filter(
        (x) => !list.some((y) => x.value === y),
      );
      return resultList;
    },
    [form, options],
  );

  useEffect(() => {
    setKnowledgeIds(tagKnowledgeIds);
  }, [setKnowledgeIds, tagKnowledgeIds]);

  const { fields, append, remove } = useFieldArray({
    control: form.control,
    name: FieldKey,
  });
  return (
    <FormField
      control={form.control}
      name={FieldKey as any}
      render={() => (
        <FormItem>
          <FormLabel>{t('knowledgeConfiguration.tags')}</FormLabel>
          <div>
            {fields.map((item, name) => {
              return (
                <div key={item.id} className="flex gap-3 items-center mb-4">
                  <div className="flex flex-1 gap-8">
                    <FormField
                      control={form.control}
                      name={`${FieldKey}.${name}.tag` as any}
                      render={({ field }) => (
                        <FormItem className="w-2/3">
                          <FormControl className="w-full">
                            <div>
                              <SelectWithSearch
                                options={filterOptions(name)}
                                placeholder={t(
                                  'knowledgeConfiguration.tagName',
                                )}
                                value={field.value}
                                onChange={field.onChange}
                              />
                            </div>
                          </FormControl>
                          <FormMessage />
                        </FormItem>
                      )}
                    />
                    <FormField
                      control={form.control}
                      name={`${FieldKey}.${name}.frequency`}
                      render={({ field }) => (
                        <FormItem>
                          <FormControl>
                            <NumberInput
                              value={field.value}
                              onChange={field.onChange}
                              placeholder={t(
                                'knowledgeConfiguration.frequency',
                              )}
                              max={10}
                              min={0}
                            />
                          </FormControl>
                          <FormMessage />
                        </FormItem>
                      )}
                    />
                  </div>
                  <CircleMinus
                    onClick={() => remove(name)}
                    className="text-red-500"
                  />
                </div>
              );
            })}
            <Button
              variant="dashed"
              className="w-full flex items-center justify-center gap-2"
              onClick={() => append({ tag: '', frequency: 0 })}
            >
              <Plus size={16} />
              {t('knowledgeConfiguration.addTag')}
            </Button>
          </div>
        </FormItem>
      )}
    />
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TagFeatureItem
**Imports** (10): @/components/originui/select-with-search, @/components/ui/button, @/components/ui/input, @/hooks/knowledge-hooks, @/hooks/use-knowledge-request, lucide-react, react, react-hook-form, react-i18next, ../../utils

## Detailed Component Breakdown

### Component/Function: `FieldKey`

### Component/Function: `TagFeatureItem`


## Dependencies & Imports

- `../../utils`
- `@/components/originui/select-with-search`
- `@/components/ui/button`
- `@/components/ui/input`
- `@/hooks/knowledge-hooks`
- `@/hooks/use-knowledge-request`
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

- Potential test files: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`, `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [tag-feature-item.tsx_kw.md](./tag-feature-item.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.969983*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
