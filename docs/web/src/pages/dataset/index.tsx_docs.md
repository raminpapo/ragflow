# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,515 bytes (1.48 KB)
- **Lines**: 49
- **Words**: 119
- **Characters**: 1,515
- **Last Modified**: 2025-11-19T02:13:24.748588
- **Extension**: `.tsx`

## Original Source

```tsx
import { PageHeader } from '@/components/page-header';
import {
  Breadcrumb,
  BreadcrumbItem,
  BreadcrumbLink,
  BreadcrumbList,
  BreadcrumbPage,
  BreadcrumbSeparator,
} from '@/components/ui/breadcrumb';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchKnowledgeBaseConfiguration } from '@/hooks/use-knowledge-request';
import { useTranslation } from 'react-i18next';
import { Outlet } from 'umi';
import { SideBar } from './sidebar';

export default function DatasetWrapper() {
  const { navigateToDatasetList } = useNavigatePage();
  const { t } = useTranslation();
  const { data } = useFetchKnowledgeBaseConfiguration();

  return (
    <section className="flex h-full flex-col w-full">
      <PageHeader>
        <Breadcrumb>
          <BreadcrumbList>
            <BreadcrumbItem>
              <BreadcrumbLink onClick={navigateToDatasetList}>
                {t('knowledgeDetails.dataset')}
              </BreadcrumbLink>
            </BreadcrumbItem>
            <BreadcrumbSeparator />
            <BreadcrumbItem>
              <BreadcrumbPage className="w-28 whitespace-nowrap text-ellipsis overflow-hidden">
                {data.name}
              </BreadcrumbPage>
            </BreadcrumbItem>
          </BreadcrumbList>
        </Breadcrumb>
      </PageHeader>
      <div className="flex flex-1 min-h-0">
        <SideBar></SideBar>
        <div className="flex-1 overflow-auto">
          <Outlet />
        </div>
      </div>
    </section>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): DatasetWrapper
**Imports** (6): @/components/page-header, @/hooks/logic-hooks/navigate-hooks, @/hooks/use-knowledge-request, react-i18next, umi, ./sidebar

## Detailed Component Breakdown

### Component/Function: `DatasetWrapper`


## Dependencies & Imports

- `./sidebar`
- `@/components/page-header`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/hooks/use-knowledge-request`
- `react-i18next`
- `umi`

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

- Potential test files: `web/src/pages/dataset/index.tsx`, `web/src/pages/dataset/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.469639*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
