# File Documentation: dropdown.tsx

## File Metadata
- **Path**: `web/src/pages/agent/canvas/node/dropdown.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,505 bytes (1.47 KB)
- **Lines**: 59
- **Words**: 124
- **Characters**: 1,505
- **Last Modified**: 2025-11-19T02:13:24.566586
- **Extension**: `.tsx`

## Original Source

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

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/canvas/node/dropdown.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NodeDropdown
**Imports** (8): @/components/operate-dropdown, @ant-design/icons, antd, react, react-i18next, ../../constant, ../../hooks, ../../store

## Detailed Component Breakdown

### Component/Function: `NodeDropdown`


## Dependencies & Imports

- `../../constant`
- `../../hooks`
- `../../store`
- `@/components/operate-dropdown`
- `@ant-design/icons`
- `antd`
- `react-i18next`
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

- Potential test files: `web/src/pages/agent/canvas/node/dropdown.tsx`, `web/src/pages/agent/canvas/node/dropdown.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [dropdown.tsx_kw.md](./dropdown.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.656593*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
