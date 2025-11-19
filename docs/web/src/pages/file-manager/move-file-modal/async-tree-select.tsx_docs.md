# File Documentation: async-tree-select.tsx

## File Metadata
- **Path**: `web/src/pages/file-manager/move-file-modal/async-tree-select.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,905 bytes (1.86 KB)
- **Lines**: 70
- **Words**: 158
- **Characters**: 1,905
- **Last Modified**: 2025-11-19T02:13:24.765588
- **Extension**: `.tsx`

## Original Source

```tsx
import { useFetchPureFileList } from '@/hooks/file-manager-hooks';
import { IFile } from '@/interfaces/database/file-manager';
import type { GetProp, TreeSelectProps } from 'antd';
import { TreeSelect } from 'antd';
import { useCallback, useEffect, useState } from 'react';
import { useTranslation } from 'react-i18next';

type DefaultOptionType = GetProp<TreeSelectProps, 'treeData'>[number];

interface IProps {
  value?: string;
  onChange?: (value: string) => void;
}

const AsyncTreeSelect = ({ value, onChange }: IProps) => {
  const { t } = useTranslation();
  const { fetchList } = useFetchPureFileList();
  const [treeData, setTreeData] = useState<Omit<DefaultOptionType, 'label'>[]>(
    [],
  );

  const onLoadData: TreeSelectProps['loadData'] = useCallback(
    async ({ id }) => {
      const ret = await fetchList(id);
      if (ret.code === 0) {
        setTreeData((tree) => {
          return tree.concat(
            ret.data.files
              .filter((x: IFile) => x.type === 'folder')
              .map((x: IFile) => ({
                id: x.id,
                pId: x.parent_id,
                value: x.id,
                title: x.name,
                isLeaf:
                  typeof x.has_child_folder === 'boolean'
                    ? !x.has_child_folder
                    : false,
              })),
          );
        });
      }
    },
    [fetchList],
  );

  const handleChange = (newValue: string) => {
    onChange?.(newValue);
  };

  useEffect(() => {
    onLoadData?.({ id: '', props: '' });
  }, [onLoadData]);

  return (
    <TreeSelect
      treeDataSimpleMode
      style={{ width: '100%' }}
      value={value}
      dropdownStyle={{ maxHeight: 400, overflow: 'auto' }}
      placeholder={t('fileManager.pleaseSelect')}
      onChange={handleChange}
      loadData={onLoadData}
      treeData={treeData}
    />
  );
};

export default AsyncTreeSelect;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/file-manager/move-file-modal/async-tree-select.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): AsyncTreeSelect
**Imports** (6): @/hooks/file-manager-hooks, @/interfaces/database/file-manager, antd, antd, react, react-i18next

## Detailed Component Breakdown

### Component/Function: `AsyncTreeSelect`


## Dependencies & Imports

- `@/hooks/file-manager-hooks`
- `@/interfaces/database/file-manager`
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

- Potential test files: `web/src/pages/file-manager/move-file-modal/async-tree-select.tsx`, `web/src/pages/file-manager/move-file-modal/async-tree-select.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [async-tree-select.tsx_kw.md](./async-tree-select.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.605963*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
