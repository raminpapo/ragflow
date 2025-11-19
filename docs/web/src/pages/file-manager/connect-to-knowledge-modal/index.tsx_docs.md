# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/file-manager/connect-to-knowledge-modal/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,626 bytes (1.59 KB)
- **Lines**: 63
- **Words**: 136
- **Characters**: 1,626
- **Last Modified**: 2025-11-19T02:13:24.763588
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { useFetchKnowledgeList } from '@/hooks/knowledge-hooks';
import { IModalProps } from '@/interfaces/common';
import { filterOptionsByInput } from '@/utils/common-util';
import { Form, Modal, Select } from 'antd';
import { useEffect } from 'react';

const ConnectToKnowledgeModal = ({
  visible,
  hideModal,
  onOk,
  initialValue,
  loading,
}: IModalProps<string[]> & { initialValue: string[] }) => {
  const [form] = Form.useForm();
  const { list } = useFetchKnowledgeList();
  const { t } = useTranslate('fileManager');

  const options = list?.map((item) => ({
    label: item.name,
    value: item.id,
  }));

  const handleOk = async () => {
    const values = await form.getFieldsValue();
    const knowledgeIds = values.knowledgeIds ?? [];
    return onOk?.(knowledgeIds);
  };

  useEffect(() => {
    if (visible) {
      form.setFieldValue('knowledgeIds', initialValue);
    }
  }, [visible, initialValue, form]);

  return (
    <Modal
      title={t('addToKnowledge')}
      open={visible}
      onOk={handleOk}
      onCancel={hideModal}
      confirmLoading={loading}
    >
      <Form form={form}>
        <Form.Item name="knowledgeIds" noStyle>
          <Select
            mode="multiple"
            allowClear
            showSearch
            style={{ width: '100%' }}
            placeholder={t('pleaseSelect')}
            options={options}
            optionFilterProp="children"
            filterOption={filterOptionsByInput}
          />
        </Form.Item>
      </Form>
    </Modal>
  );
};

export default ConnectToKnowledgeModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/file-manager/connect-to-knowledge-modal/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ConnectToKnowledgeModal
**Imports** (6): @/hooks/common-hooks, @/hooks/knowledge-hooks, @/interfaces/common, @/utils/common-util, antd, react

## Detailed Component Breakdown

### Component/Function: `ConnectToKnowledgeModal`


## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/knowledge-hooks`
- `@/interfaces/common`
- `@/utils/common-util`
- `antd`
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

- Potential test files: `web/src/pages/file-manager/connect-to-knowledge-modal/index.tsx`, `web/src/pages/file-manager/connect-to-knowledge-modal/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.585970*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
