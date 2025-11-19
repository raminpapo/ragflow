# Documentation: mcp.ts

**Path**: `web/src/interfaces/request/mcp.ts`  
**Lines**: 17  
**Size**: 391 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { IExportedMcpServer } from '@/interfaces/database/mcp';

export interface ITestMcpRequestBody {
  server_type: string;
  url: string;
  headers?: Record<string, any>;
  variables?: Record<string, any>;
  timeout?: number;
}

export interface IImportMcpServersRequestBody {
  mcpServers: Record<
    string,
    Pick<IExportedMcpServer, 'type' | 'url' | 'authorization_token'>
  >;
}

```

## Overview

**Imports** (1 total):
```typescript
import { IExportedMcpServer } from '@/interfaces/database/mcp';
```

**Interfaces** (2): ITestMcpRequestBody, IImportMcpServersRequestBody


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): @/interfaces/database/mcp

**Related Files in `web/src/interfaces/request/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mcp.ts`, `mcp_test.ts`