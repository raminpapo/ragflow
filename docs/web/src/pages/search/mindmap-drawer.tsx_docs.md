# Documentation: mindmap-drawer.tsx

**Path**: `web/src/pages/search/mindmap-drawer.tsx`  
**Lines**: 37  
**Size**: 939 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (5 total):
```typescript
import IndentedTree from '@/components/indented-tree/indented-tree';
import { IModalProps } from '@/interfaces/common';
import { Drawer, Flex, Progress } from 'antd';
import { useTranslation } from 'react-i18next';
import { usePendingMindMap } from './hooks';
```

**Interfaces** (1): IProps

**Functions/Constants** (2): MindMapDrawer, percent


## Detailed Component Walkthrough

### `MindMapDrawer`
**Type**: Function/Component
**Parameters**: `{ data, hideModal, visible, loading }: IProps`


## Dependencies and Relationships

**External Dependencies** (4): @/components/indented-tree/indented-tree, @/interfaces/common, antd, react-i18next
**Relative Imports** (1): ./hooks

**Related Files in `web/src/pages/search/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mindmap-drawer.tsx`, `mindmap-drawer_test.tsx`