# File Documentation: dataset-card.tsx

## File Metadata
- **Path**: `web/src/pages/datasets/dataset-card.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,712 bytes (1.67 KB)
- **Lines**: 56
- **Words**: 155
- **Characters**: 1,712
- **Last Modified**: 2025-11-19T02:13:24.753588
- **Extension**: `.tsx`

## Original Source

```tsx
import { HomeCard } from '@/components/home-card';
import { MoreButton } from '@/components/more-button';
import { SharedBadge } from '@/components/shared-badge';
import { Card, CardContent } from '@/components/ui/card';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { IKnowledge } from '@/interfaces/database/knowledge';
import { t } from 'i18next';
import { ChevronRight } from 'lucide-react';
import { DatasetDropdown } from './dataset-dropdown';
import { useRenameDataset } from './use-rename-dataset';

export type DatasetCardProps = {
  dataset: IKnowledge;
} & Pick<ReturnType<typeof useRenameDataset>, 'showDatasetRenameModal'>;

export function DatasetCard({
  dataset,
  showDatasetRenameModal,
}: DatasetCardProps) {
  const { navigateToDataset } = useNavigatePage();

  return (
    <HomeCard
      data={{
        ...dataset,
        description: `${dataset.doc_num} ${t('knowledgeDetails.files')}`,
      }}
      moreDropdown={
        <DatasetDropdown
          showDatasetRenameModal={showDatasetRenameModal}
          dataset={dataset}
        >
          <MoreButton></MoreButton>
        </DatasetDropdown>
      }
      sharedBadge={<SharedBadge>{dataset.nickname}</SharedBadge>}
      onClick={navigateToDataset(dataset.id)}
    />
  );
}

export function SeeAllCard() {
  const { navigateToDatasetList } = useNavigatePage();

  return (
    <Card
      className="w-full flex-none h-full cursor-pointer"
      onClick={navigateToDatasetList}
    >
      <CardContent className="p-2.5 pt-1 w-full h-full flex items-center justify-center gap-1.5 text-text-secondary">
        See All <ChevronRight className="size-4" />
      </CardContent>
    </Card>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/datasets/dataset-card.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (3): type, DatasetCard, SeeAllCard
**Imports** (10): @/components/home-card, @/components/more-button, @/components/shared-badge, @/components/ui/card, @/hooks/logic-hooks/navigate-hooks, @/interfaces/database/knowledge, i18next, lucide-react, ./dataset-dropdown, ./use-rename-dataset

## Detailed Component Breakdown

### Component/Function: `DatasetCard`

### Component/Function: `SeeAllCard`


## Dependencies & Imports

- `./dataset-dropdown`
- `./use-rename-dataset`
- `@/components/home-card`
- `@/components/more-button`
- `@/components/shared-badge`
- `@/components/ui/card`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/interfaces/database/knowledge`
- `i18next`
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

- Potential test files: `web/src/pages/datasets/dataset-card.tsx`, `web/src/pages/datasets/dataset-card.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [dataset-card.tsx_kw.md](./dataset-card.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.521443*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
