# File Documentation: added-source-card.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/data-source/component/added-source-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,626 bytes (2.56 KB)
- **Lines**: 68
- **Words**: 251
- **Characters**: 2,626
- **Last Modified**: 2025-11-19T02:13:24.811588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Button } from '@/components/ui/button';
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { Settings, Trash2 } from 'lucide-react';
import { useDeleteDataSource } from '../hooks';
import { IDataSorceInfo, IDataSourceBase } from '../interface';
import { delSourceModal } from './delete-source-modal';

export type IAddedSourceCardProps = IDataSorceInfo & {
  list: IDataSourceBase[];
};
export const AddedSourceCard = (props: IAddedSourceCardProps) => {
  const { list, name, icon } = props;
  const { handleDelete } = useDeleteDataSource();
  const { navigateToDataSourceDetail } = useNavigatePage();
  const toDetail = (id: string) => {
    navigateToDataSourceDetail(id);
  };
  return (
    <Card className="bg-transparent border border-border-button px-5 pt-[10px] pb-5 rounded-md">
      <CardHeader className="flex flex-row items-center justify-between space-y-0 p-0 pb-3">
        {/* <Users className="mr-2 h-5 w-5 text-[#1677ff]" /> */}
        <CardTitle className="text-base items-center flex gap-1 font-normal">
          {icon}
          {name}
        </CardTitle>
      </CardHeader>
      <CardContent className="p-2 flex flex-col gap-2">
        {list.map((item) => (
          <div
            key={item.id}
            className="flex flex-row items-center justify-between rounded-md bg-bg-card px-[10px] py-4"
          >
            <div className="text-sm text-text-secondary ">{item.name}</div>
            <div className="text-sm text-text-secondary  flex gap-2">
              <Button
                variant={'ghost'}
                className="rounded-lg px-2 py-1 bg-transparent hover:bg-bg-card"
                onClick={() => {
                  toDetail(item.id);
                }}
              >
                <Settings size={14} />
              </Button>
              {/* <ConfirmDeleteDialog onOk={() => handleDelete(item)}> */}
              <Button
                variant={'ghost'}
                className="rounded-lg px-2 py-1 bg-transparent hover:bg-state-error-5 hover:text-state-error"
                onClick={() =>
                  delSourceModal({
                    data: item,
                    onOk: () => {
                      handleDelete(item);
                    },
                  })
                }
              >
                <Trash2 className="cursor-pointer" size={14} />
              </Button>
              {/* </ConfirmDeleteDialog> */}
            </div>
          </div>
        ))}
      </CardContent>
    </Card>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/data-source/component/added-source-card.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): type, AddedSourceCard
**Imports** (7): @/components/ui/button, @/components/ui/card, @/hooks/logic-hooks/navigate-hooks, lucide-react, ../hooks, ../interface, ./delete-source-modal

## Detailed Component Breakdown

### Component/Function: `AddedSourceCard`


## Dependencies & Imports

- `../hooks`
- `../interface`
- `./delete-source-modal`
- `@/components/ui/button`
- `@/components/ui/card`
- `@/hooks/logic-hooks/navigate-hooks`
- `lucide-react`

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

- Potential test files: `web/src/pages/user-setting/data-source/component/added-source-card.tsx`, `web/src/pages/user-setting/data-source/component/added-source-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [added-source-card.tsx_kw.md](./added-source-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.066271*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
