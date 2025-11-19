# File Documentation: search-service.ts

## File Metadata
- **Path**: `web/src/services/search-service.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,088 bytes (1.06 KB)
- **Lines**: 55
- **Words**: 87
- **Characters**: 1,088
- **Last Modified**: 2025-11-19T02:13:24.840589
- **Extension**: `.ts`

## Original Source

```typescript
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';

const {
  createSearch,
  getSearchList,
  deleteSearch,
  getSearchDetail,
  updateSearchSetting,
  askShare,
  mindmapShare,
  getRelatedQuestionsShare,
  getSearchDetailShare,
} = api;
const methods = {
  createSearch: {
    url: createSearch,
    method: 'post',
  },
  getSearchList: {
    url: getSearchList,
    method: 'post',
  },
  deleteSearch: { url: deleteSearch, method: 'post' },
  getSearchDetail: {
    url: getSearchDetail,
    method: 'get',
  },
  updateSearchSetting: {
    url: updateSearchSetting,
    method: 'post',
  },
  askShare: {
    url: askShare,
    method: 'post',
  },
  mindmapShare: {
    url: mindmapShare,
    method: 'post',
  },
  getRelatedQuestionsShare: {
    url: getRelatedQuestionsShare,
    method: 'post',
  },

  getSearchDetailShare: {
    url: getSearchDetailShare,
    method: 'get',
  },
} as const;
const searchService = registerServer<keyof typeof methods>(methods, request);

export default searchService;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/services/search-service.ts`.

## Structure Analysis

**Exports** (1): searchService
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

- Potential test files: `web/src/services/search-service.ts`, `web/src/services/search-service.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [search-service.ts_kw.md](./search-service.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.346996*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
