# Documentation: dropdown.tsx

**Path**: `web/src/pages/agent/canvas/node/dropdown.tsx`  
**Lines**: 59  
**Size**: 1505 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import OperateDropdown from '@/components/operate-dropdown';
import { CopyOutlined } from '@ant-design/icons';
import { Flex, MenuProps } from 'antd';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { Operator } from '../../constant';
import { useDuplicateNode } from '../../hooks';
import useGraphStore from '../../store';

interface IProps {
  id: string;
  iconFontColor?: string;
  label: string;
}

const NodeDropdown = ({ id, iconFontColor, label }: IProps) => {
  const { t } = useTranslation();
  const deleteNodeById = useGraphStore((store) => store.deleteNodeById);
  const deleteIterationNodeById = useGraphStore(
    (store) => store.deleteIterationNodeById,
  );

  const deleteNode = useCallback(() => {
    if (label === Operator.Iteration) {
      deleteIterationNodeById(id);
    } else {
      deleteNodeById(id);
    }
  }, [label, deleteIterationNodeById, id, deleteNodeById]);

  const duplicateNode = useDuplicateNode();

  const items: MenuProps['items'] = [
    {
      key: '2',
      onClick: () => duplicateNode(id, label),
      label: (
        <Flex justify={'space-between'}>
          {t('common.copy')}
          <CopyOutlined />
        </Flex>
      ),
    },
  ];

  return (
    <OperateDropdown
      iconFontSize={22}
      height={14}
      deleteItem={deleteNode}
      items={items}
      needsDeletionValidation={false}
      iconFontColor={iconFontColor}
    ></OperateDropdown>
  );
};

export default NodeDropdown;

```

## Overview

**Imports** (8 total):
```typescript
import OperateDropdown from '@/components/operate-dropdown';
import { CopyOutlined } from '@ant-design/icons';
import { Flex, MenuProps } from 'antd';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { Operator } from '../../constant';
import { useDuplicateNode } from '../../hooks';
import useGraphStore from '../../store';
```

**Interfaces** (1): IProps

**Functions/Constants** (6): NodeDropdown, deleteNodeById, deleteIterationNodeById, deleteNode, duplicateNode, items


## Detailed Component Walkthrough

### `NodeDropdown`
**Type**: Function/Component
**Parameters**: `{ id, iconFontColor, label }: IProps`


## Dependencies and Relationships

**External Dependencies** (5): @/components/operate-dropdown, @ant-design/icons, antd, react, react-i18next
**Relative Imports** (3): ../../constant, ../../hooks, ../../store

**Related Files in `web/src/pages/agent/canvas/node/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dropdown.tsx`, `dropdown_test.tsx`