# Documentation: search-service.ts

**Path**: `web/src/services/search-service.ts`  
**Lines**: 55  
**Size**: 1088 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (3 total):
```typescript
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';
```

**Functions/Constants** (2): methods, searchService


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (3): @/utils/api, @/utils/register-server, @/utils/request

**Related Files in `web/src/services/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_search-service.ts`, `search-service_test.ts`