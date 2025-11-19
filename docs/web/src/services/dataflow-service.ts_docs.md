# Documentation: dataflow-service.ts

**Path**: `web/src/services/dataflow-service.ts`  
**Lines**: 38  
**Size**: 662 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import api from '@/utils/api';
import { registerNextServer } from '@/utils/register-server';

const {
  listDataflow,
  removeDataflow,
  fetchDataflow,
  runDataflow,
  setDataflow,
} = api;

const methods = {
  listDataflow: {
    url: listDataflow,
    method: 'get',
  },
  removeDataflow: {
    url: removeDataflow,
    method: 'post',
  },
  fetchDataflow: {
    url: fetchDataflow,
    method: 'get',
  },
  runDataflow: {
    url: runDataflow,
    method: 'post',
  },
  setDataflow: {
    url: setDataflow,
    method: 'post',
  },
} as const;

const dataflowService = registerNextServer<keyof typeof methods>(methods);

export default dataflowService;

```

## Overview

**Imports** (2 total):
```typescript
import api from '@/utils/api';
import { registerNextServer } from '@/utils/register-server';
```

**Functions/Constants** (2): methods, dataflowService


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (2): @/utils/api, @/utils/register-server

**Related Files in `web/src/services/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_dataflow-service.ts`, `dataflow-service_test.ts`