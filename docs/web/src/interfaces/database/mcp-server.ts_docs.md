# Documentation: mcp-server.ts

**Path**: `web/src/interfaces/database/mcp-server.ts`  
**Lines**: 20  
**Size**: 381 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Interfaces** (2): IMcpServerVariable, IMcpServerInfo


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships


**Related Files in `web/src/interfaces/database/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_mcp-server.ts`, `mcp-server_test.ts`