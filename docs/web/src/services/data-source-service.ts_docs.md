# File Documentation: data-source-service.ts

## File Metadata
- **Path**: `web/src/services/data-source-service.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,324 bytes (1.29 KB)
- **Lines**: 43
- **Words**: 132
- **Characters**: 1,324
- **Last Modified**: 2025-11-19T02:13:24.838589
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/services/data-source-service.ts`.

Contains 0 class(es) and approximately 7 function(s).

## Structure Analysis

**Exports** (8): deleteDataSource, dataSourceResume, dataSourceRebuild, getDataSourceLogs, featchDataSourceDetail, startGoogleDriveWebAuth, pollGoogleDriveWebAuthResult, dataSourceService
**Imports** (3): @/utils/api, @/utils/register-server, @/utils/request

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/utils/api`
- `@/utils/register-server`
- `@/utils/request`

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

- Potential test files: `web/src/services/data-source-service.ts`, `web/src/services/data-source-service.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

9 keywords identified. See [data-source-service.ts_kw.md](./data-source-service.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.322355*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
