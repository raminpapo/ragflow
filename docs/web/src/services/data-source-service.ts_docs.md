# Documentation: data-source-service.ts

**Path**: `web/src/services/data-source-service.ts`  
**Lines**: 43  
**Size**: 1324 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';

const { dataSourceSet, dataSourceList } = api;
const methods = {
  dataSourceSet: {
    url: dataSourceSet,
    method: 'post',
  },
  dataSourceList: {
    url: dataSourceList,
    method: 'get',
  },
} as const;
const dataSourceService = registerServer<keyof typeof methods>(
  methods,
  request,
);

export const deleteDataSource = (id: string) =>
  request.post(api.dataSourceDel(id));
export const dataSourceResume = (id: string, data: { resume: boolean }) => {
  return request.put(api.dataSourceResume(id), { data });
};

export const dataSourceRebuild = (id: string, data: { kb_id: string }) => {
  return request.put(api.dataSourceRebuild(id), { data });
};

export const getDataSourceLogs = (id: string, params?: any) =>
  request.get(api.dataSourceLogs(id), { params });
export const featchDataSourceDetail = (id: string) =>
  request.get(api.dataSourceDetail(id));

export const startGoogleDriveWebAuth = (payload: { credentials: string }) =>
  request.post(api.googleDriveWebAuthStart, { data: payload });

export const pollGoogleDriveWebAuthResult = (payload: { flow_id: string }) =>
  request.post(api.googleDriveWebAuthResult, { data: payload });

export default dataSourceService;

```

## Overview

**Imports** (3 total):
```typescript
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';
```

**Functions/Constants** (9): methods, dataSourceService, deleteDataSource, dataSourceResume, dataSourceRebuild, getDataSourceLogs, featchDataSourceDetail, startGoogleDriveWebAuth, pollGoogleDriveWebAuthResult


## Detailed Component Walkthrough

### `deleteDataSource`
**Type**: Function/Component
**Parameters**: `id: string`

### `dataSourceResume`
**Type**: Function/Component
**Parameters**: `id: string, data: { resume: boolean }`

### `dataSourceRebuild`
**Type**: Function/Component
**Parameters**: `id: string, data: { kb_id: string }`

### `getDataSourceLogs`
**Type**: Function/Component
**Parameters**: `id: string, params?: any`

### `featchDataSourceDetail`
**Type**: Function/Component
**Parameters**: `id: string`

### `startGoogleDriveWebAuth`
**Type**: Function/Component
**Parameters**: `payload: { credentials: string }`

### `pollGoogleDriveWebAuthResult`
**Type**: Function/Component
**Parameters**: `payload: { flow_id: string }`


## Dependencies and Relationships

**External Dependencies** (3): @/utils/api, @/utils/register-server, @/utils/request

**Related Files in `web/src/services/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_data-source-service.ts`, `data-source-service_test.ts`