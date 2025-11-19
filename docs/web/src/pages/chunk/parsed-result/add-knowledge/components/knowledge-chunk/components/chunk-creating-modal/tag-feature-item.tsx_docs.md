# Documentation: tag-feature-item.tsx

**Path**: `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`  
**Lines**: 137  
**Size**: 4767 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (11 total):
```typescript
import { SelectWithSearch } from '@/components/originui/select-with-search';
import { Button } from '@/components/ui/button';
import {
import { NumberInput } from '@/components/ui/input';
import { useFetchTagListByKnowledgeIds } from '@/hooks/knowledge-hooks';
import { useFetchKnowledgeBaseConfiguration } from '@/hooks/use-knowledge-request';
import { CircleMinus, Plus } from 'lucide-react';
import { useCallback, useEffect, useMemo } from 'react';
import { useFieldArray, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { FormListItem } from '../../utils';
```

**Functions/Constants** (9): FieldKey, TagFeatureItem, form, tagKnowledgeIds, options, filterOptions, tags, list, resultList


## Detailed Component Walkthrough

### `TagFeatureItem`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (9): @/components/originui/select-with-search, @/components/ui/button, @/components/ui/input, @/hooks/knowledge-hooks, @/hooks/use-knowledge-request, lucide-react, react, react-hook-form, react-i18next
**Relative Imports** (1): ../../utils

**Related Files in `web/src/pages/chunk/parsed-result/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_tag-feature-item.tsx`, `tag-feature-item_test.tsx`