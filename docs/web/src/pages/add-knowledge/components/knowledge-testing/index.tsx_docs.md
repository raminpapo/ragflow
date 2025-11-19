# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/add-knowledge/components/knowledge-testing/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,890 bytes (1.85 KB)
- **Lines**: 69
- **Words**: 134
- **Characters**: 1,890
- **Last Modified**: 2025-11-19T02:13:24.548585
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  useTestChunkAllRetrieval,
  useTestChunkRetrieval,
} from '@/hooks/knowledge-hooks';
import { Flex, Form } from 'antd';
import { useMemo, useState } from 'react';
import TestingControl from './testing-control';
import TestingResult from './testing-result';

import styles from './index.less';

const KnowledgeTesting = () => {
  const [form] = Form.useForm();
  const {
    data: retrievalData,
    testChunk,
    loading: retrievalLoading,
  } = useTestChunkRetrieval();
  const {
    data: allRetrievalData,
    testChunkAll,
    loading: allRetrievalLoading,
  } = useTestChunkAllRetrieval();
  const [selectedDocumentIds, setSelectedDocumentIds] = useState<string[]>([]);

  const handleTesting = async (documentIds: string[] = []) => {
    const values = await form.validateFields();
    const params = {
      ...values,
      vector_similarity_weight: 1 - values.vector_similarity_weight,
    };

    if (Array.isArray(documentIds) && documentIds.length > 0) {
      testChunk({
        ...params,
        doc_ids: documentIds,
      });
    } else {
      testChunkAll({
        ...params,
        doc_ids: [],
      });
    }
  };

  const testingResult = useMemo(() => {
    return selectedDocumentIds.length > 0 ? retrievalData : allRetrievalData;
  }, [allRetrievalData, retrievalData, selectedDocumentIds.length]);

  return (
    <Flex className={styles.testingWrapper} gap={16}>
      <TestingControl
        form={form}
        handleTesting={handleTesting}
        selectedDocumentIds={selectedDocumentIds}
      ></TestingControl>
      <TestingResult
        data={testingResult}
        loading={retrievalLoading || allRetrievalLoading}
        handleTesting={handleTesting}
        selectedDocumentIds={selectedDocumentIds}
        setSelectedDocumentIds={setSelectedDocumentIds}
      ></TestingResult>
    </Flex>
  );
};

export default KnowledgeTesting;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/add-knowledge/components/knowledge-testing/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): KnowledgeTesting
**Imports** (5): antd, react, ./testing-control, ./testing-result, ./index.less

## Detailed Component Breakdown

### Component/Function: `KnowledgeTesting`


## Dependencies & Imports

- `./index.less`
- `./testing-control`
- `./testing-result`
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

⚠️ **Security**: Uses `eval()` or `exec()` - potential code injection risk.

## Related Files

- Potential test files: `web/src/pages/add-knowledge/components/knowledge-testing/index.tsx`, `web/src/pages/add-knowledge/components/knowledge-testing/index.tsx`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

7 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.494036*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
