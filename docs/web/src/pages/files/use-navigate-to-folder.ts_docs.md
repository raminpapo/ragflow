# Documentation: use-navigate-to-folder.ts

**Path**: `web/src/pages/files/use-navigate-to-folder.ts`  
**Lines**: 29  
**Size**: 790 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (4 total):
```typescript
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useFetchParentFolderList } from '@/hooks/use-file-request';
import { Routes } from '@/routes';
import { useCallback } from 'react';
```

**Functions/Constants** (4): useNavigateToOtherFolder, navigateToOtherFolder, useSelectBreadcrumbItems, parentFolderList


## Detailed Component Walkthrough

### `useNavigateToOtherFolder`
**Type**: Function/Component

### `useSelectBreadcrumbItems`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/logic-hooks/navigate-hooks, @/hooks/use-file-request, @/routes, react

**Related Files in `web/src/pages/files/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-navigate-to-folder.ts`, `use-navigate-to-folder_test.ts`