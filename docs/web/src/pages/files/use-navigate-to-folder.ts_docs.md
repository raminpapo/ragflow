# File Documentation: use-navigate-to-folder.ts

## File Metadata
- **Path**: `web/src/pages/files/use-navigate-to-folder.ts`
- **Type**: TypeScript Source Code
- **Size**: 790 bytes (0.77 KB)
- **Lines**: 29
- **Words**: 64
- **Characters**: 790
- **Last Modified**: 2025-11-19T02:13:24.770588
- **Extension**: `.ts`

## Original Source

```typescript
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchParentFolderList } from '@/hooks/use-file-request';
import { Routes } from '@/routes';
import { useCallback } from 'react';

export const useNavigateToOtherFolder = () => {
  const { navigateToFiles } = useNavigatePage();

  const navigateToOtherFolder = useCallback(
    (folderId: string) => {
      navigateToFiles(folderId);
    },
    [navigateToFiles],
  );

  return navigateToOtherFolder;
};

export const useSelectBreadcrumbItems = () => {
  const parentFolderList = useFetchParentFolderList();

  return parentFolderList.length === 1
    ? []
    : parentFolderList.map((x) => ({
        title: x.name === '/' ? 'root' : x.name,
        path: `${Routes.Files}?folderId=${x.id}`,
      }));
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/files/use-navigate-to-folder.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (2): useNavigateToOtherFolder, useSelectBreadcrumbItems
**Imports** (4): @/hooks/logic-hooks/navigate-hooks, @/hooks/use-file-request, @/routes, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/logic-hooks/navigate-hooks`
- `@/hooks/use-file-request`
- `@/routes`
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

- Potential test files: `web/src/pages/files/use-navigate-to-folder.ts`, `web/src/pages/files/use-navigate-to-folder.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-navigate-to-folder.ts_kw.md](./use-navigate-to-folder.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.678609*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
