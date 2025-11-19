# File Documentation: common-item.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/common-item.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,516 bytes (1.48 KB)
- **Lines**: 53
- **Words**: 114
- **Characters**: 1,516
- **Last Modified**: 2025-11-19T02:13:24.538585
- **Extension**: `.tsx`

## Original Source

```tsx
import { useTranslate } from '@/hooks/common-hooks';
import { useHandleChunkMethodSelectChange } from '@/hooks/logic-hooks';
import { Form, Select } from 'antd';
import { memo } from 'react';
import {
  useHasParsedDocument,
  useSelectChunkMethodList,
  useSelectEmbeddingModelOptions,
} from '../hooks';

export const EmbeddingModelItem = memo(function EmbeddingModelItem() {
  const { t } = useTranslate('knowledgeConfiguration');
  const embeddingModelOptions = useSelectEmbeddingModelOptions();
  const disabled = useHasParsedDocument();

  return (
    <Form.Item
      name="embd_id"
      label={t('embeddingModel')}
      rules={[{ required: true }]}
      tooltip={t('embeddingModelTip')}
    >
      <Select
        placeholder={t('embeddingModelPlaceholder')}
        options={embeddingModelOptions}
        disabled={disabled}
      ></Select>
    </Form.Item>
  );
});

export const ChunkMethodItem = memo(function ChunkMethodItem() {
  const { t } = useTranslate('knowledgeConfiguration');
  const form = Form.useFormInstance();
  const handleChunkMethodSelectChange = useHandleChunkMethodSelectChange(form);
  const parserList = useSelectChunkMethodList();

  return (
    <Form.Item
      name="parser_id"
      label={t('chunkMethod')}
      tooltip={t('chunkMethodTip')}
      rules={[{ required: true }]}
    >
      <Select
        placeholder={t('chunkMethodPlaceholder')}
        onChange={handleChunkMethodSelectChange}
        options={parserList}
      ></Select>
    </Form.Item>
  );
});

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-setting/configuration/common-item.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): EmbeddingModelItem, ChunkMethodItem
**Imports** (4): @/hooks/common-hooks, @/hooks/logic-hooks, antd, react

## Detailed Component Breakdown

### Component/Function: `EmbeddingModelItem`

### Component/Function: `EmbeddingModelItem`

### Component/Function: `ChunkMethodItem`

### Component/Function: `ChunkMethodItem`


## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/logic-hooks`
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

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-setting/configuration/common-item.tsx`, `web/src/pages/add-knowledge/components/knowledge-setting/configuration/common-item.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [common-item.tsx_kw.md](./common-item.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.391328*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
