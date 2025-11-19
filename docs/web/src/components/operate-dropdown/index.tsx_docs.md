# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/operate-dropdown/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,065 bytes (2.02 KB)
- **Lines**: 91
- **Words**: 154
- **Characters**: 2,065
- **Last Modified**: 2025-11-19T02:13:24.449584
- **Extension**: `.tsx`

## Original Source

```tsx
import { useShowDeleteConfirm } from '@/hooks/common-hooks';
import { DeleteOutlined, MoreOutlined } from '@ant-design/icons';
import { Dropdown, MenuProps, Space } from 'antd';
import { useTranslation } from 'react-i18next';

import React, { useMemo } from 'react';
import styles from './index.less';

interface IProps {
  deleteItem: () => Promise<any> | void;
  iconFontSize?: number;
  iconFontColor?: string;
  items?: MenuProps['items'];
  height?: number;
  needsDeletionValidation?: boolean;
  showDeleteItems?: boolean;
}

const OperateDropdown = ({
  deleteItem,
  children,
  iconFontSize = 30,
  iconFontColor = 'gray',
  items: otherItems = [],
  height = 24,
  needsDeletionValidation = true,
  showDeleteItems = true,
}: React.PropsWithChildren<IProps>) => {
  const { t } = useTranslation();
  const showDeleteConfirm = useShowDeleteConfirm();

  const handleDelete = () => {
    if (needsDeletionValidation) {
      showDeleteConfirm({ onOk: deleteItem });
    } else {
      deleteItem();
    }
  };

  const handleDropdownMenuClick: MenuProps['onClick'] = ({ domEvent, key }) => {
    domEvent.preventDefault();
    domEvent.stopPropagation();
    if (key === '1') {
      handleDelete();
    }
  };

  const items: MenuProps['items'] = useMemo(() => {
    const items = [];

    if (showDeleteItems) {
      items.push({
        key: '1',
        label: (
          <Space>
            {t('common.delete')}
            <DeleteOutlined />
          </Space>
        ),
      });
    }

    return [...items, ...otherItems];
  }, [showDeleteItems, otherItems, t]);

  return (
    <Dropdown
      menu={{
        items,
        onClick: handleDropdownMenuClick,
      }}
    >
      {children || (
        <span className={styles.delete}>
          <MoreOutlined
            rotate={90}
            style={{
              fontSize: iconFontSize,
              color: iconFontColor,
              cursor: 'pointer',
              height,
            }}
          />
        </span>
      )}
    </Dropdown>
  );
};

export default OperateDropdown;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/operate-dropdown/index.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): OperateDropdown
**Imports** (6): @/hooks/common-hooks, @ant-design/icons, antd, react-i18next, react, ./index.less

## Detailed Component Breakdown

### Component/Function: `OperateDropdown`


## Dependencies & Imports

- `./index.less`
- `@/hooks/common-hooks`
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

- Potential test files: `web/src/components/operate-dropdown/index.tsx`, `web/src/components/operate-dropdown/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.370147*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
