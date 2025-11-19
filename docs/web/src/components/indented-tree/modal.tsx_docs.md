# Documentation: modal.tsx

**Path**: `web/src/components/indented-tree/modal.tsx`  
**Lines**: 31  
**Size**: 726 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { useTranslation } from 'react-i18next';
import IndentedTree from './indented-tree';

import { useFetchKnowledgeGraph } from '@/hooks/knowledge-hooks';
import { IModalProps } from '@/interfaces/common';
import { Modal } from 'antd';

const IndentedTreeModal = ({
  visible,
  hideModal,
}: IModalProps<any> & { documentId: string }) => {
  const { data } = useFetchKnowledgeGraph();
  const { t } = useTranslation();

  return (
    <Modal
      title={t('chunk.mind')}
      open={visible}
      onCancel={hideModal}
      width={'90vw'}
      footer={null}
    >
      <section>
        <IndentedTree data={data?.mind_map} show></IndentedTree>
      </section>
    </Modal>
  );
};

export default IndentedTreeModal;

```

## Overview

**Imports** (5 total):
```typescript
import { useTranslation } from 'react-i18next';
import IndentedTree from './indented-tree';
import { useFetchKnowledgeGraph } from '@/hooks/knowledge-hooks';
import { IModalProps } from '@/interfaces/common';
import { Modal } from 'antd';
```

**Functions/Constants** (1): IndentedTreeModal


## Detailed Component Walkthrough

### `IndentedTreeModal`
**Type**: Function/Component
**Parameters**: `{
  visible,
  hideModal,
}: IModalProps<any> & { documentId: string }`


## Dependencies and Relationships

**External Dependencies** (4): react-i18next, @/hooks/knowledge-hooks, @/interfaces/common, antd
**Relative Imports** (1): ./indented-tree

**Related Files in `web/src/components/indented-tree/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_modal.tsx`, `modal_test.tsx`