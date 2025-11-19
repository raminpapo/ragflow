# File Documentation: datasets.tsx

## File Metadata
- **Path**: `web/src/pages/home/datasets.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,156 bytes (2.11 KB)
- **Lines**: 64
- **Words**: 160
- **Characters**: 2,156
- **Last Modified**: 2025-11-19T02:13:24.772588
- **Extension**: `.tsx`

## Original Source

```tsx
import { CardSineLineContainer } from '@/components/card-singleline-container';
import { RenameDialog } from '@/components/rename-dialog';
import { HomeIcon } from '@/components/svg-icon';
import { CardSkeleton } from '@/components/ui/skeleton';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchNextKnowledgeListByPage } from '@/hooks/use-knowledge-request';
import { useTranslation } from 'react-i18next';
import { DatasetCard } from '../datasets/dataset-card';
import { useRenameDataset } from '../datasets/use-rename-dataset';
import { SeeAllAppCard } from './application-card';

export function Datasets() {
  const { t } = useTranslation();
  const { kbs, loading } = useFetchNextKnowledgeListByPage();
  const {
    datasetRenameLoading,
    initialDatasetName,
    onDatasetRenameOk,
    datasetRenameVisible,
    hideDatasetRenameModal,
    showDatasetRenameModal,
  } = useRenameDataset();
  const { navigateToDatasetList } = useNavigatePage();

  return (
    <section>
      <h2 className="text-2xl font-semibold mb-6 flex gap-2.5 items-center">
        {/* <IconFont name="data" className="size-8"></IconFont> */}
        <HomeIcon name="datasets" width={'32'} />
        {t('header.dataset')}
      </h2>
      <div className="">
        {loading ? (
          <div className="flex-1">
            <CardSkeleton />
          </div>
        ) : (
          <CardSineLineContainer>
            {kbs
              ?.slice(0, 6)
              .map((dataset) => (
                <DatasetCard
                  key={dataset.id}
                  dataset={dataset}
                  showDatasetRenameModal={showDatasetRenameModal}
                ></DatasetCard>
              ))}
            {<SeeAllAppCard click={navigateToDatasetList}></SeeAllAppCard>}
          </CardSineLineContainer>
          // </div>
        )}
      </div>
      {datasetRenameVisible && (
        <RenameDialog
          hideModal={hideDatasetRenameModal}
          onOk={onDatasetRenameOk}
          initialName={initialDatasetName}
          loading={datasetRenameLoading}
        ></RenameDialog>
      )}
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/home/datasets.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): Datasets
**Imports** (10): @/components/card-singleline-container, @/components/rename-dialog, @/components/svg-icon, @/components/ui/skeleton, @/hooks/logic-hooks/navigate-hooks, @/hooks/use-knowledge-request, react-i18next, ../datasets/dataset-card, ../datasets/use-rename-dataset, ./application-card

## Detailed Component Breakdown

### Component/Function: `Datasets`


## Dependencies & Imports

- `../datasets/dataset-card`
- `../datasets/use-rename-dataset`
- `./application-card`
- `@/components/card-singleline-container`
- `@/components/rename-dialog`
- `@/components/svg-icon`
- `@/components/ui/skeleton`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/hooks/use-knowledge-request`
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

- Potential test files: `web/src/pages/home/datasets.tsx`, `web/src/pages/home/datasets.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [datasets.tsx_kw.md](./datasets.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.708706*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
