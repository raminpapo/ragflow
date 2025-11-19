# Documentation: route-hook.ts

**Path**: `web/src/hooks/route-hook.ts`  
**Lines**: 92  
**Size**: 2448 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import {
  KnowledgeRouteKey,
  KnowledgeSearchParams,
} from '@/constants/knowledge';
import { useCallback } from 'react';
import { useLocation, useNavigate, useSearchParams } from 'umi';

export enum SegmentIndex {
  Second = '2',
  Third = '3',
}

export const useSegmentedPathName = (index: SegmentIndex) => {
  const { pathname } = useLocation();

  const pathArray = pathname.split('/');
  return pathArray[index] || '';
};

export const useSecondPathName = () => {
  return useSegmentedPathName(SegmentIndex.Second);
};

export const useThirdPathName = () => {
  return useSegmentedPathName(SegmentIndex.Third);
};

export const useGetKnowledgeSearchParams = () => {
  const [currentQueryParameters] = useSearchParams();

  return {
    type: currentQueryParameters.get(KnowledgeSearchParams.Type) || '',
    documentId:
      currentQueryParameters.get(KnowledgeSearchParams.DocumentId) || '',
    knowledgeId:
      currentQueryParameters.get(KnowledgeSearchParams.KnowledgeId) || '',
  };
};

export const useNavigateWithFromState = () => {
  const navigate = useNavigate();
  return useCallback(
    (path: string) => {
      navigate(path, { state: { from: path } });
    },
    [navigate],
  );
};

export const useNavigateToDataset = () => {
  const navigate = useNavigate();
  const { knowledgeId } = useGetKnowledgeSearchParams();

  return useCallback(() => {
    navigate(`/knowledge/${KnowledgeRouteKey.Dataset}?id=${knowledgeId}`);
  }, [knowledgeId, navigate]);
};

export const useGetPaginationParams = () => {
  const [currentQueryParameters] = useSearchParams();

  return {
    page: currentQueryParameters.get('page') || 1,
    size: currentQueryParameters.get('size') || 10,
  };
};

export const useSetPaginationParams = () => {
  const [queryParameters, setSearchParams] = useSearchParams();
  // const newQueryParameters: URLSearchParams = useMemo(
  //   () => new URLSearchParams(queryParameters.toString()),
  //   [queryParameters],
  // );

  const setPaginationParams = useCallback(
    (page: number = 1, pageSize?: number) => {
      queryParameters.set('page', page.toString());
      if (pageSize) {
        queryParameters.set('size', pageSize.toString());
      }
      setSearchParams(queryParameters);
    },
    [setSearchParams, queryParameters],
  );

  return {
    setPaginationParams,
    page: Number(queryParameters.get('page')) || 1,
    size: Number(queryParameters.get('size')) || 50,
  };
};

```

## Overview

**Imports** (3 total):
```typescript
import {
import { useCallback } from 'react';
import { useLocation, useNavigate, useSearchParams } from 'umi';
```

**Functions/Constants** (13): useSegmentedPathName, pathArray, useSecondPathName, useThirdPathName, useGetKnowledgeSearchParams, useNavigateWithFromState, navigate, useNavigateToDataset, navigate, useGetPaginationParams, useSetPaginationParams, newQueryParameters, setPaginationParams


## Detailed Component Walkthrough

### `useSegmentedPathName`
**Type**: Function/Component
**Parameters**: `index: SegmentIndex`

### `useSecondPathName`
**Type**: Function/Component

### `useThirdPathName`
**Type**: Function/Component

### `useGetKnowledgeSearchParams`
**Type**: Function/Component

### `useNavigateWithFromState`
**Type**: Function/Component

### `useNavigateToDataset`
**Type**: Function/Component

### `useGetPaginationParams`
**Type**: Function/Component

### `useSetPaginationParams`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): react, umi

**Related Files in `web/src/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_route-hook.ts`, `route-hook_test.ts`