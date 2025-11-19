# Documentation: index.tsx

**Path**: `web/src/pages/add-knowledge/components/knowledge-testing/index.tsx`  
**Lines**: 69  
**Size**: 1890 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (6 total):
```typescript
import {
import { Flex, Form } from 'antd';
import { useMemo, useState } from 'react';
import TestingControl from './testing-control';
import TestingResult from './testing-result';
import styles from './index.less';
```

**Functions/Constants** (5): KnowledgeTesting, handleTesting, values, params, testingResult


## Detailed Component Walkthrough

### `KnowledgeTesting`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): antd, react
**Relative Imports** (3): ./testing-control, ./testing-result, ./index.less

**Related Files in `web/src/pages/add-knowledge/components/knowledge-testing/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`