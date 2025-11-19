# File Documentation: mcp-server.ts

## File Metadata
- **Path**: `web/src/interfaces/database/mcp-server.ts`
- **Type**: TypeScript Source Code
- **Size**: 381 bytes (0.37 KB)
- **Lines**: 20
- **Words**: 34
- **Characters**: 381
- **Last Modified**: 2025-11-19T02:13:24.495585
- **Extension**: `.ts`

## Original Source

```typescript
export enum McpServerType {
    Sse = 'sse',
    StreamableHttp = 'streamable-http',
}

export interface IMcpServerVariable {
    key: string;
    name: string;
}

export interface IMcpServerInfo {
    id: string;
    name: string;
    url: string;
    server_type: McpServerType;
    description?: string;
    variables?: IMcpServerVariable[];
    headers: Map<string, string>;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/database/mcp-server.ts`.

## Structure Analysis

**Exports** (3): enum, interface, interface

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `web/src/interfaces/database/mcp-server.ts`, `web/src/interfaces/database/mcp-server.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [mcp-server.ts_kw.md](./mcp-server.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.970001*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
