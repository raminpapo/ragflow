# File Documentation: mcp.ts

## File Metadata
- **Path**: `web/src/interfaces/database/mcp.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,114 bytes (1.09 KB)
- **Lines**: 61
- **Words**: 103
- **Characters**: 1,114
- **Last Modified**: 2025-11-19T02:13:24.496585
- **Extension**: `.ts`

## Original Source

```typescript
export interface IMcpServer {
  create_date: string;
  description: null;
  id: string;
  name: string;
  server_type: string;
  update_date: string;
  url: string;
  variables: Record<string, any> & { tools?: IMCPToolObject };
}

export type IMCPToolObject = Record<string, Omit<IMCPTool, 'name'>>;

export type IMCPToolRecord = Record<string, IMCPTool>;

export interface IMcpServerListResponse {
  mcp_servers: IMcpServer[];
  total: number;
}

export interface IMCPTool {
  annotations: null;
  description: string;
  enabled: boolean;
  inputSchema: InputSchema;
  name: string;
}

interface InputSchema {
  properties: Properties;
  required: string[];
  title: string;
  type: string;
}

interface Properties {
  symbol: ISymbol;
}

interface ISymbol {
  title: string;
  type: string;
}

export interface IExportedMcpServers {
  mcpServers: McpServers;
}

interface McpServers {
  fetch_2: IExportedMcpServer;
  github_1: IExportedMcpServer;
}

export interface IExportedMcpServer {
  authorization_token: string;
  name: string;
  tool_configuration: Record<string, any>;
  type: string;
  url: string;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/database/mcp.ts`.

## Structure Analysis

**Exports** (7): interface, type, type, interface, interface, interface, interface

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

- Potential test files: `web/src/interfaces/database/mcp.ts`, `web/src/interfaces/database/mcp.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [mcp.ts_kw.md](./mcp.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.972837*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
