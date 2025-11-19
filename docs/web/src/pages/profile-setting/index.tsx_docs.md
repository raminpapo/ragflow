# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/profile-setting/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,335 bytes (1.30 KB)
- **Lines**: 48
- **Words**: 110
- **Characters**: 1,335
- **Last Modified**: 2025-11-19T02:13:24.798588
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
import { House } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import { Outlet } from 'umi';
import { SideBar } from './sidebar';

export default function ProfileSetting() {
  const { navigateToHome } = useNavigatePage();
  const { t } = useTranslation();

  return (
    <div className="flex flex-col w-full h-screen bg-background text-foreground">
      <PageHeader>
        <Breadcrumb>
          <BreadcrumbList>
            <BreadcrumbItem>
              <BreadcrumbLink onClick={navigateToHome}>
                <House className="size-4" />
              </BreadcrumbLink>
            </BreadcrumbItem>
            <BreadcrumbSeparator />
            <BreadcrumbItem>
              <BreadcrumbPage>{t('setting.profile')}</BreadcrumbPage>
            </BreadcrumbItem>
          </BreadcrumbList>
        </Breadcrumb>
      </PageHeader>

      <div className="flex flex-1 bg-muted/50">
        <SideBar></SideBar>

        <main className="flex-1 ">
          <Outlet></Outlet>
        </main>
      </div>
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/profile-setting/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ProfileSetting
**Imports** (6): @/components/page-header, @/hooks/logic-hooks/navigate-hooks, lucide-react, react-i18next, umi, ./sidebar

## Detailed Component Breakdown

### Component/Function: `ProfileSetting`


## Dependencies & Imports

- `./sidebar`
- `@/components/page-header`
- `@/hooks/logic-hooks/navigate-hooks`
- `lucide-react`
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

- Potential test files: `web/src/pages/profile-setting/index.tsx`, `web/src/pages/profile-setting/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.958487*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
