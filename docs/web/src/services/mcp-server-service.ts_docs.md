# File Documentation: mcp-server-service.ts

## File Metadata
- **Path**: `web/src/services/mcp-server-service.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,406 bytes (1.37 KB)
- **Lines**: 73
- **Words**: 119
- **Characters**: 1,406
- **Last Modified**: 2025-11-19T02:13:24.839589
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/services/mcp-server-service.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): mcpServerService, listMcpServers
**Imports** (4): @/interfaces/request/base, @/utils/api, @/utils/register-server, @/utils/request

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/interfaces/request/base`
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

- Potential test files: `web/src/services/mcp-server-service.ts`, `web/src/services/mcp-server-service.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [mcp-server-service.ts_kw.md](./mcp-server-service.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.338105*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
