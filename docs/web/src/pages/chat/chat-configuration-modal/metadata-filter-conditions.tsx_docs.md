# File Documentation: metadata-filter-conditions.tsx

## File Metadata
- **Path**: `web/src/pages/chat/chat-configuration-modal/metadata-filter-conditions.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,800 bytes (2.73 KB)
- **Lines**: 89
- **Words**: 213
- **Characters**: 2,800
- **Last Modified**: 2025-11-19T02:13:24.687587
- **Extension**: `.tsx`

## Original Source

```tsx
import { SwitchOperatorOptions } from '@/constants/agent';
import { useBuildSwitchOperatorOptions } from '@/hooks/logic-hooks/use-build-operator-options';
import { useFetchKnowledgeMetadata } from '@/hooks/use-knowledge-request';
import { MinusCircleOutlined, PlusOutlined } from '@ant-design/icons';
import {
  Button,
  Dropdown,
  Empty,
  Form,
  FormListOperation,
  Input,
  Select,
  Space,
} from 'antd';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';

export function MetadataFilterConditions({ kbIds }: { kbIds: string[] }) {
  const metadata = useFetchKnowledgeMetadata(kbIds);
  const { t } = useTranslation();
  const switchOperatorOptions = useBuildSwitchOperatorOptions();

  const renderItems = useCallback(
    (add: FormListOperation['add']) => {
      if (Object.keys(metadata.data).length === 0) {
        return [{ key: 'noData', label: <Empty></Empty> }];
      }
      return Object.keys(metadata.data).map((key) => {
        return {
          key,
          onClick: () => {
            add({
              key,
              value: '',
              op: SwitchOperatorOptions[0].value,
            });
          },
          label: key,
        };
      });
    },
    [metadata],
  );
  return (
    <Form.List name={['meta_data_filter', 'manual']}>
      {(fields, { add, remove }) => (
        <>
          {fields.map(({ key, name, ...restField }) => (
            <Space
              key={key}
              style={{ display: 'flex', marginBottom: 8 }}
              align="baseline"
            >
              <Form.Item
                {...restField}
                name={[name, 'key']}
                rules={[{ required: true, message: t('common.pleaseInput') }]}
              >
                <Input placeholder={t('common.pleaseInput')} />
              </Form.Item>
              <Form.Item {...restField} name={[name, 'op']} className="w-20">
                <Select
                  options={switchOperatorOptions}
                  popupMatchSelectWidth={false}
                />
              </Form.Item>
              <Form.Item
                {...restField}
                name={[name, 'value']}
                rules={[{ required: true, message: t('common.pleaseInput') }]}
              >
                <Input placeholder={t('common.pleaseInput')} />
              </Form.Item>
              <MinusCircleOutlined onClick={() => remove(name)} />
            </Space>
          ))}
          <Form.Item>
            <Dropdown trigger={['click']} menu={{ items: renderItems(add) }}>
              <Button type="dashed" block icon={<PlusOutlined />}>
                {t('chat.addCondition')}
              </Button>
            </Dropdown>
          </Form.Item>
        </>
      )}
    </Form.List>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/chat/chat-configuration-modal/metadata-filter-conditions.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MetadataFilterConditions
**Imports** (6): @/constants/agent, @/hooks/logic-hooks/use-build-operator-options, @/hooks/use-knowledge-request, @ant-design/icons, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `MetadataFilterConditions`


## Dependencies & Imports

- `@/constants/agent`
- `@/hooks/logic-hooks/use-build-operator-options`
- `@/hooks/use-knowledge-request`
- `@ant-design/icons`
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

- Potential test files: `web/src/pages/chat/chat-configuration-modal/metadata-filter-conditions.tsx`, `web/src/pages/chat/chat-configuration-modal/metadata-filter-conditions.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [metadata-filter-conditions.tsx_kw.md](./metadata-filter-conditions.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.857364*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
