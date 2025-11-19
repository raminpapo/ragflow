# Documentation: tag-item.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-item.tsx`  
**Lines**: 91  
**Size**: 2339 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useFetchKnowledgeList } from '@/hooks/knowledge-hooks';
import { UserOutlined } from '@ant-design/icons';
import { Avatar, Flex, Form, InputNumber, Select, Slider, Space } from 'antd';
import DOMPurify from 'dompurify';
import { useTranslation } from 'react-i18next';

export const TagSetItem = () => {
  const { t } = useTranslation();

  const { list: knowledgeList } = useFetchKnowledgeList(true);

  const knowledgeOptions = knowledgeList
    .filter((x) => x.parser_id === 'tag')
    .map((x) => ({
      label: (
        <Space>
          <Avatar size={20} icon={<UserOutlined />} src={x.avatar} />
          {x.name}
        </Space>
      ),
      value: x.id,
    }));

  return (
    <Form.Item
      label={t('knowledgeConfiguration.tagSet')}
      name={['parser_config', 'tag_kb_ids']}
      tooltip={
        <div
          dangerouslySetInnerHTML={{
            __html: DOMPurify.sanitize(t('knowledgeConfiguration.tagSetTip')),
          }}
        ></div>
      }
      rules={[
        {
          message: t('chat.knowledgeBasesMessage'),
          type: 'array',
        },
      ]}
    >
      <Select
        mode="multiple"
        options={knowledgeOptions}
        placeholder={t('chat.knowledgeBasesMessage')}
      ></Select>
    </Form.Item>
  );
};

export const TopNTagsItem = () => {
  const { t } = useTranslation();

  return (
    <Form.Item label={t('knowledgeConfiguration.topnTags')}>
      <Flex gap={20} align="center">
        <Flex flex={1}>
          <Form.Item
            name={['parser_config', 'topn_tags']}
            noStyle
            initialValue={3}
          >
            <Slider max={10} min={1} style={{ width: '100%' }} />
          </Form.Item>
        </Flex>
        <Form.Item name={['parser_config', 'topn_tags']} noStyle>
          <InputNumber max={10} min={1} />
        </Form.Item>
      </Flex>
    </Form.Item>
  );
};

export function TagItems() {
  return (
    <>
      <TagSetItem></TagSetItem>
      <Form.Item noStyle dependencies={[['parser_config', 'tag_kb_ids']]}>
        {({ getFieldValue }) => {
          const ids: string[] = getFieldValue(['parser_config', 'tag_kb_ids']);

          return (
            Array.isArray(ids) &&
            ids.length > 0 && <TopNTagsItem></TopNTagsItem>
          );
        }}
      </Form.Item>
    </>
  );
}

```

## Overview

**Imports** (5 total):
```typescript
import { useFetchKnowledgeList } from '@/hooks/knowledge-hooks';
import { UserOutlined } from '@ant-design/icons';
import { Avatar, Flex, Form, InputNumber, Select, Slider, Space } from 'antd';
import DOMPurify from 'dompurify';
import { useTranslation } from 'react-i18next';
```

**Functions/Constants** (5): TagSetItem, knowledgeOptions, TopNTagsItem, TagItems, ids


## Detailed Component Walkthrough

### `TagSetItem`
**Type**: Function/Component

### `TopNTagsItem`
**Type**: Function/Component

### `TagItems`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (5): @/hooks/knowledge-hooks, @ant-design/icons, antd, dompurify, react-i18next

**Related Files in `web/src/pages/add-knowledge/components/knowledge-setting/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_tag-item.tsx`, `tag-item_test.tsx`