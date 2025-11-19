# File Documentation: added-source-card.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/components/added-source-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,093 bytes (3.02 KB)
- **Lines**: 98
- **Words**: 274
- **Characters**: 3,093
- **Last Modified**: 2025-11-19T02:13:24.729588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Card, CardContent, CardHeader, CardTitle } from '@/components/ui/card';
import { cn } from '@/lib/utils';
import {
  IDataSorceInfo,
  IDataSourceBase,
} from '@/pages/user-setting/data-source/interface';
import { Check } from 'lucide-react';
import { useMemo } from 'react';

export type IAddedSourceCardProps = IDataSorceInfo & {
  filterString: string;
  list: IDataSourceBase[];
  selectedList: IDataSourceBase[];
  setSelectedList: (list: IDataSourceBase[]) => void;
};
export const AddedSourceCard = (props: IAddedSourceCardProps) => {
  const {
    list: originList,
    name,
    icon,
    filterString,
    selectedList,
    setSelectedList,
  } = props;

  const list = useMemo(() => {
    return originList.map((item) => {
      const checked = selectedList?.some((i) => i.id === item.id) || false;
      return {
        ...item,
        checked: checked,
      };
    });
  }, [originList, selectedList]);

  const filterList = useMemo(
    () => list.filter((item) => item.name.indexOf(filterString) > -1),
    [filterString, list],
  );

  // const { navigateToDataSourceDetail } = useNavigatePage();
  // const toDetail = (id: string) => {
  //   navigateToDataSourceDetail(id);
  // };

  const onCheck = (item: IDataSourceBase & { checked: boolean }) => {
    if (item.checked) {
      setSelectedList(selectedList.filter((i) => i.id !== item.id));
    } else {
      setSelectedList([...(selectedList || []), item]);
    }
  };
  return (
    <>
      {filterList.length > 0 && (
        <Card className="bg-transparent border border-border-button px-5 pt-[10px] pb-5 rounded-md">
          <CardHeader className="flex flex-row items-center justify-between space-y-0 p-0 pb-3">
            {/* <Users className="mr-2 h-5 w-5 text-[#1677ff]" /> */}
            <CardTitle className="text-base flex gap-1 font-normal">
              {icon}
              {name}
            </CardTitle>
          </CardHeader>
          <CardContent className="p-2 flex flex-col gap-2">
            {filterList.map((item) => (
              <div
                key={item.id}
                className={cn(
                  'flex flex-row items-center justify-between rounded-md bg-bg-card px-2 py-1 cursor-pointer',
                  // { hidden: item.name.indexOf(filterString) <= -1 },
                )}
                onClick={() => {
                  console.log('item--->', item);
                  // toDetail(item.id);
                  onCheck(item);
                }}
              >
                <div className="text-sm text-text-secondary ">{item.name}</div>
                <div className="text-sm text-text-secondary  flex gap-2">
                  {item.checked && (
                    <Check
                      className="cursor-pointer"
                      size={14}
                      // onClick={() => {
                      //   toDetail(item.id);
                      // }}
                    />
                  )}
                </div>
              </div>
            ))}
          </CardContent>
        </Card>
      )}
    </>
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-setting/components/added-source-card.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (2): type, AddedSourceCard
**Imports** (4): @/components/ui/card, @/lib/utils, lucide-react, react

## Detailed Component Breakdown

### Component/Function: `AddedSourceCard`


## Dependencies & Imports

- `@/components/ui/card`
- `@/lib/utils`
- `lucide-react`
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

- Potential test files: `web/src/pages/dataset/dataset-setting/components/added-source-card.tsx`, `web/src/pages/dataset/dataset-setting/components/added-source-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [added-source-card.tsx_kw.md](./added-source-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.254037*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
