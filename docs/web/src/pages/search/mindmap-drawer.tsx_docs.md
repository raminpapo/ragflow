# File Documentation: mindmap-drawer.tsx

## File Metadata
- **Path**: `web/src/pages/search/mindmap-drawer.tsx`
- **Type**: TypeScript React Component
- **Size**: 939 bytes (0.92 KB)
- **Lines**: 37
- **Words**: 86
- **Characters**: 939
- **Last Modified**: 2025-11-19T02:13:24.807588
- **Extension**: `.tsx`

## Original Source

```tsx
import IndentedTree from '@/components/indented-tree/indented-tree';
import { IModalProps } from '@/interfaces/common';
import { Drawer, Flex, Progress } from 'antd';
import { useTranslation } from 'react-i18next';
import { usePendingMindMap } from './hooks';

interface IProps extends IModalProps<any> {
  data: any;
}

const MindMapDrawer = ({ data, hideModal, visible, loading }: IProps) => {
  const { t } = useTranslation();
  const percent = usePendingMindMap();
  return (
    <Drawer
      title={t('chunk.mind')}
      onClose={hideModal}
      open={visible}
      width={'40vw'}
    >
      {loading ? (
        <Flex justify="center">
          <Progress type="circle" percent={percent} size={200} />
        </Flex>
      ) : (
        <IndentedTree
          data={data}
          show
          style={{ width: '100%', height: '100%' }}
        ></IndentedTree>
      )}
    </Drawer>
  );
};

export default MindMapDrawer;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/search/mindmap-drawer.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): MindMapDrawer
**Imports** (5): @/components/indented-tree/indented-tree, @/interfaces/common, antd, react-i18next, ./hooks

## Detailed Component Breakdown

### Component/Function: `MindMapDrawer`


## Dependencies & Imports

- `./hooks`
- `@/components/indented-tree/indented-tree`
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

- Potential test files: `web/src/pages/search/mindmap-drawer.tsx`, `web/src/pages/search/mindmap-drawer.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [mindmap-drawer.tsx_kw.md](./mindmap-drawer.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.047427*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
