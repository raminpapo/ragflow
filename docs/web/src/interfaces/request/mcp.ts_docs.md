# File Documentation: mcp.ts

## File Metadata
- **Path**: `web/src/interfaces/request/mcp.ts`
- **Type**: TypeScript Source Code
- **Size**: 391 bytes (0.38 KB)
- **Lines**: 17
- **Words**: 34
- **Characters**: 391
- **Last Modified**: 2025-11-19T02:13:24.499585
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/request/mcp.ts`.

## Structure Analysis

**Exports** (2): interface, interface
**Imports** (1): @/interfaces/database/mcp

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/interfaces/database/mcp`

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

- Potential test files: `web/src/interfaces/request/mcp.ts`, `web/src/interfaces/request/mcp.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [mcp.ts_kw.md](./mcp.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.009314*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
