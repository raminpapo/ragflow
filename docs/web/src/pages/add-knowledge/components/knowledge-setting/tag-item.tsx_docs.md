# File Documentation: tag-item.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/tag-item.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,339 bytes (2.28 KB)
- **Lines**: 91
- **Words**: 193
- **Characters**: 2,339
- **Last Modified**: 2025-11-19T02:13:24.543585
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/tag-item.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): TagSetItem, TopNTagsItem, TagItems
**Imports** (5): @/hooks/knowledge-hooks, @ant-design/icons, antd, dompurify, react-i18next

## Detailed Component Breakdown

### Component/Function: `TagSetItem`

### Component/Function: `TopNTagsItem`

### Component/Function: `TagItems`


## Dependencies & Imports

- `@/hooks/knowledge-hooks`
- `@ant-design/icons`
- `antd`
- `dompurify`
- `react-i18next`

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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/tag-item.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/tag-item.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [tag-item.tsx_kw.md](./tag-item.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.456166*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
