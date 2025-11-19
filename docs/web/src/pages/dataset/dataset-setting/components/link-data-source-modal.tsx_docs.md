# File Documentation: link-data-source-modal.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/components/link-data-source-modal.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,527 bytes (2.47 KB)
- **Lines**: 87
- **Words**: 208
- **Characters**: 2,527
- **Last Modified**: 2025-11-19T02:13:24.730587
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import { SearchInput } from '@/components/ui/input';
import { Modal } from '@/components/ui/modal/modal';
import { IConnector } from '@/interfaces/database/knowledge';
import { useListDataSource } from '@/pages/user-setting/data-source/hooks';
import { IDataSourceBase } from '@/pages/user-setting/data-source/interface';
import { t } from 'i18next';
import { useEffect, useState } from 'react';
import { AddedSourceCard } from './added-source-card';

const LinkDataSourceModal = ({
  selectedList,
  open,
  setOpen,
  onSubmit,
}: {
  selectedList: IConnector[];
  open: boolean;
  setOpen: (open: boolean) => void;
  onSubmit?: (list: IDataSourceBase[] | undefined) => void;
}) => {
  const [list, setList] = useState<IDataSourceBase[]>();
  const [fileterString, setFileterString] = useState('');

  useEffect(() => {
    setList(selectedList);
  }, [selectedList]);

  const { categorizedList } = useListDataSource();
  const handleFormSubmit = (values: any) => {
    console.log(values, selectedList);
    onSubmit?.(list);
  };
  return (
    <Modal
      className="!w-[560px]"
      title={t('knowledgeConfiguration.linkDataSource')}
      open={open}
      onCancel={() => {
        setList(selectedList);
      }}
      onOpenChange={setOpen}
      showfooter={false}
    >
      <div className="flex flex-col gap-4 ">
        {/* {JSON.stringify(selectedList)} */}
        <SearchInput
          value={fileterString}
          onChange={(e) => setFileterString(e.target.value)}
        />
        <div className="flex flex-col gap-3">
          {categorizedList.map((item, index) => (
            <AddedSourceCard
              key={index}
              selectedList={list as IDataSourceBase[]}
              setSelectedList={(list) => setList(list)}
              filterString={fileterString}
              {...item}
            />
          ))}
        </div>
        <div className="flex justify-end gap-1">
          <Button
            type="button"
            variant={'outline'}
            className="btn-primary"
            onClick={() => {
              setOpen(false);
            }}
          >
            {t('modal.cancelText')}
          </Button>
          <Button
            type="button"
            variant={'default'}
            className="btn-primary"
            onClick={handleFormSubmit}
          >
            {t('modal.okText')}
          </Button>
        </div>
      </div>
    </Modal>
  );
};
export default LinkDataSourceModal;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-setting/components/link-data-source-modal.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): LinkDataSourceModal
**Imports** (9): @/components/ui/button, @/components/ui/input, @/components/ui/modal/modal, @/interfaces/database/knowledge, @/pages/user-setting/data-source/hooks, @/pages/user-setting/data-source/interface, i18next, react, ./added-source-card

## Detailed Component Breakdown

### Component/Function: `LinkDataSourceModal`


## Dependencies & Imports

- `./added-source-card`
- `@/components/ui/button`
- `@/components/ui/input`
- `@/components/ui/modal/modal`
- `@/interfaces/database/knowledge`
- `@/pages/user-setting/data-source/hooks`
- `@/pages/user-setting/data-source/interface`
- `i18next`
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

- Potential test files: `web/src/pages/dataset/dataset-setting/components/link-data-source-modal.tsx`, `web/src/pages/dataset/dataset-setting/components/link-data-source-modal.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [link-data-source-modal.tsx_kw.md](./link-data-source-modal.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.266256*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
