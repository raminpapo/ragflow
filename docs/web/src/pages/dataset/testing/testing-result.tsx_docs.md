# File Documentation: testing-result.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/testing/testing-result.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,802 bytes (3.71 KB)
- **Lines**: 122
- **Words**: 344
- **Characters**: 3,802
- **Last Modified**: 2025-11-19T02:13:24.752588
- **Extension**: `.tsx`

## Original Source

```tsx
import Empty from '@/components/empty/empty';
import { FormContainer } from '@/components/form-container';
import { FilterButton } from '@/components/list-filter-bar';
import { FilterPopover } from '@/components/list-filter-bar/filter-popover';
import { FilterCollection } from '@/components/list-filter-bar/interface';
import { RAGFlowPagination } from '@/components/ui/ragflow-pagination';
import { useTranslate } from '@/hooks/common-hooks';
import { useTestRetrieval } from '@/hooks/use-knowledge-request';
import { ITestingChunk } from '@/interfaces/database/knowledge';
import { t } from 'i18next';
import camelCase from 'lodash/camelCase';
import { useMemo } from 'react';

const similarityList: Array<{ field: keyof ITestingChunk; label: string }> = [
  { field: 'similarity', label: 'Hybrid Similarity' },
  { field: 'term_similarity', label: 'Term Similarity' },
  { field: 'vector_similarity', label: 'Vector Similarity' },
];

const ChunkTitle = ({ item }: { item: ITestingChunk }) => {
  const { t } = useTranslate('knowledgeDetails');
  return (
    <div className="flex gap-3 text-xs text-text-sub-title-invert italic">
      {similarityList.map((x) => (
        <div key={x.field} className="space-x-1">
          <span>{((item[x.field] as number) * 100).toFixed(2)}</span>
          <span>{t(camelCase(x.field))}</span>
        </div>
      ))}
    </div>
  );
};

type TestingResultProps = Pick<
  ReturnType<typeof useTestRetrieval>,
  | 'data'
  | 'filterValue'
  | 'handleFilterSubmit'
  | 'page'
  | 'pageSize'
  | 'onPaginationChange'
  | 'loading'
>;

export function TestingResult({
  filterValue,
  handleFilterSubmit,
  page,
  pageSize,
  loading,
  onPaginationChange,
  data,
}: TestingResultProps) {
  const filters: FilterCollection[] = useMemo(() => {
    return [
      {
        field: 'doc_ids',
        label: 'File',
        list:
          data.doc_aggs?.map((x) => ({
            id: x.doc_id,
            label: x.doc_name,
            count: x.count,
          })) ?? [],
      },
    ];
  }, [data.doc_aggs]);

  return (
    <div className="p-4 flex-1">
      <div className="flex justify-between pb-2.5">
        <span className="text-text-primary font-semibold text-2xl">
          {t('knowledgeDetails.testResults')}
        </span>
        <FilterPopover
          filters={filters}
          onChange={handleFilterSubmit}
          value={filterValue}
        >
          <FilterButton></FilterButton>
        </FilterPopover>
      </div>
      {data.chunks?.length > 0 && !loading && (
        <>
          <section className="flex flex-col gap-5 overflow-auto h-[calc(100vh-241px)] scrollbar-thin mb-5">
            {data.chunks?.map((x) => (
              <FormContainer key={x.chunk_id} className="px-5 py-2.5">
                <ChunkTitle item={x}></ChunkTitle>
                <p className="!mt-2.5"> {x.content_with_weight}</p>
              </FormContainer>
            ))}
          </section>
          <RAGFlowPagination
            total={data.total}
            onChange={onPaginationChange}
            current={page}
            pageSize={pageSize}
          ></RAGFlowPagination>
        </>
      )}
      {!data.chunks?.length && !loading && (
        <div className="flex justify-center items-center w-full h-[calc(100vh-241px)]">
          <div>
            <Empty>
              {data.isRuned && (
                <div className="text-text-secondary">
                  {t('knowledgeDetails.noTestResultsForRuned')}
                </div>
              )}
              {!data.isRuned && (
                <div className="text-text-secondary">
                  {t('knowledgeDetails.noTestResultsForNotRuned')}
                </div>
              )}
            </Empty>
          </div>
        </div>
      )}
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/testing/testing-result.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): TestingResult
**Imports** (12): @/components/empty/empty, @/components/form-container, @/components/list-filter-bar, @/components/list-filter-bar/filter-popover, @/components/list-filter-bar/interface, @/components/ui/ragflow-pagination, @/hooks/common-hooks, @/hooks/use-knowledge-request, @/interfaces/database/knowledge, i18next, lodash/camelCase, react

## Detailed Component Breakdown

### Component/Function: `ChunkTitle`

### Component/Function: `TestingResult`


## Dependencies & Imports

- `@/components/empty/empty`
- `@/components/form-container`
- `@/components/list-filter-bar/filter-popover`
- `@/components/list-filter-bar/interface`
- `@/components/list-filter-bar`
- `@/components/ui/ragflow-pagination`
- `@/hooks/common-hooks`
- `@/hooks/use-knowledge-request`
- `@/interfaces/database/knowledge`
- `i18next`
- `lodash/camelCase`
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

- Potential test files: `web/src/pages/dataset/testing/testing-result.tsx`, `web/src/pages/dataset/testing/testing-result.tsx`

## Testing

This appears to be a test file with approximately 0 test case(s).

## Keywords Extracted

8 keywords identified. See [testing-result.tsx_kw.md](./testing-result.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.518617*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
