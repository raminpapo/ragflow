# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/user-setting/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,520 bytes (1.48 KB)
- **Lines**: 56
- **Words**: 129
- **Characters**: 1,520
- **Last Modified**: 2025-11-19T02:13:24.814588
- **Extension**: `.tsx`

## Original Source

```tsx
import { Outlet } from 'umi';
import { SideBar } from './sidebar';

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
import { cn } from '@/lib/utils';
import { House } from 'lucide-react';
import { useTranslation } from 'react-i18next';
import styles from './index.less';

const UserSetting = () => {
  const { t } = useTranslation();
  const { navigateToHome } = useNavigatePage();

  return (
    <section className="flex flex-col h-full">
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
      <div
        className={cn(
          styles.settingWrapper,
          'overflow-auto flex flex-1 pt-4 pr-4 pb-4',
        )}
      >
        <SideBar></SideBar>
        <div className={cn(styles.outletWrapper, 'flex flex-1 rounded-lg')}>
          <Outlet></Outlet>
        </div>
      </div>
    </section>
  );
};

export default UserSetting;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/user-setting/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): UserSetting
**Imports** (8): umi, ./sidebar, @/components/page-header, @/hooks/logic-hooks/navigate-hooks, @/lib/utils, lucide-react, react-i18next, ./index.less

## Detailed Component Breakdown

### Component/Function: `UserSetting`


## Dependencies & Imports

- `./index.less`
- `./sidebar`
- `@/components/page-header`
- `@/hooks/logic-hooks/navigate-hooks`
- `@/lib/utils`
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

- Potential test files: `web/src/pages/user-setting/index.tsx`, `web/src/pages/user-setting/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.114998*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
