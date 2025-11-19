# Documentation: mcp-server-service.ts

**Path**: `web/src/services/mcp-server-service.ts`  
**Lines**: 73  
**Size**: 1406 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { IPaginationRequestBody } from '@/interfaces/request/base';
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';

const {
  listMcpServer,
  createMcpServer,
  updateMcpServer,
  deleteMcpServer,
  getMcpServer,
  importMcpServer,
  exportMcpServer,
  listMcpServerTools,
  testMcpServerTool,
  cacheMcpServerTool,
  testMcpServer,
} = api;

const methods = {
  list: {
    url: listMcpServer,
    method: 'post',
  },
  get: {
    url: getMcpServer,
    method: 'get',
  },
  create: {
    url: createMcpServer,
    method: 'post',
  },
  update: {
    url: updateMcpServer,
    method: 'post',
  },
  delete: {
    url: deleteMcpServer,
    method: 'post',
  },
  import: {
    url: importMcpServer,
    method: 'post',
  },
  export: {
    url: exportMcpServer,
    method: 'post',
  },
  listTools: {
    url: listMcpServerTools,
    method: 'post',
  },
  testTool: {
    url: testMcpServerTool,
    method: 'post',
  },
  cacheTool: {
    url: cacheMcpServerTool,
    method: 'post',
  },
  test: {
    url: testMcpServer,
    method: 'post',
  },
} as const;

const mcpServerService = registerServer<keyof typeof methods>(methods, request);

export default mcpServerService;

export const listMcpServers = (params?: IPaginationRequestBody, body?: any) =>
  request.post(api.listMcpServer, { data: body || {}, params });

```

## Overview

**Imports** (7 total):
```typescript
import { IPaginationRequestBody } from '@/interfaces/request/base';
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';
  importMcpServer,
  import: {
    url: importMcpServer,
```

**Functions/Constants** (3): methods, mcpServerService, listMcpServers


## Detailed Component Walkthrough

### `listMcpServers`
**Type**: Function/Component
**Parameters**: `params?: IPaginationRequestBody, body?: any`


## Dependencies and Relationships

**External Dependencies** (4): @/interfaces/request/base, @/utils/api, @/utils/register-server, @/utils/request

**Related Files in `web/src/services/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mcp-server-service.ts`, `mcp-server-service_test.ts`