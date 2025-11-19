# File Documentation: tag-feature-item.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,463 bytes (3.38 KB)
- **Lines**: 108
- **Words**: 257
- **Characters**: 3,463
- **Last Modified**: 2025-11-19T02:13:24.520585
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  useFetchKnowledgeBaseConfiguration,
  useFetchTagListByKnowledgeIds,
} from '@/hooks/knowledge-hooks';
import { MinusCircleOutlined, PlusOutlined } from '@ant-design/icons';
import { Button, Form, InputNumber, Select } from 'antd';
import { useCallback, useEffect, useMemo } from 'react';
import { useTranslation } from 'react-i18next';
import { FormListItem } from '../../utils';

const FieldKey = 'tag_feas';

export const TagFeatureItem = () => {
  const form = Form.useFormInstance();
  const { t } = useTranslation();
  const { data: knowledgeConfiguration } = useFetchKnowledgeBaseConfiguration();

  const { setKnowledgeIds, list } = useFetchTagListByKnowledgeIds();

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
      const tags: FormListItem[] = form.getFieldValue(FieldKey) ?? [];

      // Exclude it's own current data
      const list = tags
        .filter((x, idx) => x && index !== idx)
        .map((x) => x.tag);

      // Exclude the selected data from other options from one's own options.
      return options.filter((x) => !list.some((y) => x.value === y));
    },
    [form, options],
  );

  useEffect(() => {
    setKnowledgeIds(tagKnowledgeIds);
  }, [setKnowledgeIds, tagKnowledgeIds]);

  return (
    <Form.Item label={t('knowledgeConfiguration.tags')}>
      <Form.List name={FieldKey} initialValue={[]}>
        {(fields, { add, remove }) => (
          <>
            {fields.map(({ key, name, ...restField }) => (
              <div key={key} className="flex gap-3 items-center">
                <div className="flex flex-1  gap-8">
                  <Form.Item
                    {...restField}
                    name={[name, 'tag']}
                    rules={[
                      { required: true, message: t('common.pleaseSelect') },
                    ]}
                    className="w-2/3"
                  >
                    <Select
                      showSearch
                      placeholder={t('knowledgeConfiguration.tagName')}
                      options={filterOptions(name)}
                    />
                  </Form.Item>
                  <Form.Item
                    {...restField}
                    name={[name, 'frequency']}
                    rules={[
                      { required: true, message: t('common.pleaseInput') },
                    ]}
                  >
                    <InputNumber
                      placeholder={t('knowledgeConfiguration.frequency')}
                      max={10}
                      min={0}
                    />
                  </Form.Item>
                </div>
                <MinusCircleOutlined
                  onClick={() => remove(name)}
                  className="mb-6"
                />
              </div>
            ))}
            <Form.Item>
              <Button
                type="dashed"
                onClick={() => add()}
                block
                icon={<PlusOutlined />}
              >
                {t('knowledgeConfiguration.addTag')}
              </Button>
            </Form.Item>
          </>
        )}
      </Form.List>
    </Form.Item>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): TagFeatureItem
**Imports** (5): @ant-design/icons, antd, react, react-i18next, ../../utils

## Detailed Component Breakdown

### Component/Function: `FieldKey`

### Component/Function: `TagFeatureItem`


## Dependencies & Imports

- `../../utils`
- `@ant-design/icons`
- `antd`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`, `web/src/pages/add-knowledge/components/knowledge-chunk/components/chunk-creating-modal/tag-feature-item.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [tag-feature-item.tsx_kw.md](./tag-feature-item.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.266674*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
