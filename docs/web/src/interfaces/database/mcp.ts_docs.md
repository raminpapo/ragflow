# Documentation: mcp.ts

**Path**: `web/src/interfaces/database/mcp.ts`  
**Lines**: 61  
**Size**: 1114 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Interfaces** (9): IMcpServer, IMcpServerListResponse, IMCPTool, InputSchema, Properties, ISymbol, IExportedMcpServers, McpServers, IExportedMcpServer

**Type Definitions** (2): IMCPToolObject, IMCPToolRecord


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/interfaces/database/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mcp.ts`, `mcp_test.ts`