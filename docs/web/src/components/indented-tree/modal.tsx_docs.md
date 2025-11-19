# File Documentation: modal.tsx

## File Metadata
- **Path**: `web/src/components/indented-tree/modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 726 bytes (0.71 KB)
- **Lines**: 31
- **Words**: 65
- **Characters**: 726
- **Last Modified**: 2025-11-19T02:13:24.415584
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/indented-tree/modal.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): IndentedTreeModal
**Imports** (5): react-i18next, ./indented-tree, @/hooks/knowledge-hooks, @/interfaces/common, antd

## Detailed Component Breakdown

### Component/Function: `IndentedTreeModal`


## Dependencies & Imports

- `./indented-tree`
- `@/hooks/knowledge-hooks`
- `@/interfaces/common`
- `antd`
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

- Potential test files: `web/src/components/indented-tree/modal.tsx`, `web/src/components/indented-tree/modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [modal.tsx_kw.md](./modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.081204*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
