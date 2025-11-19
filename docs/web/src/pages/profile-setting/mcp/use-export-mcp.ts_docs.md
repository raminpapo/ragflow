# Documentation: use-export-mcp.ts

**Path**: `web/src/pages/profile-setting/mcp/use-export-mcp.ts`  
**Lines**: 22  
**Size**: 532 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useExportMcpServer } from '@/hooks/use-mcp-request';
import { downloadJsonFile } from '@/utils/file-util';
import { useCallback } from 'react';

export function useExportMcp() {
  const { exportMcpServer } = useExportMcpServer();

  const handleExportMcpJson = useCallback(
    (ids: string[]) => async () => {
      const data = await exportMcpServer(ids);
      if (data.code === 0) {
        downloadJsonFile(data.data, `mcp.json`);
      }
    },
    [exportMcpServer],
  );

  return {
    handleExportMcpJson,
  };
}

```

## Overview

**Imports** (3 total):
```typescript
import { useExportMcpServer } from '@/hooks/use-mcp-request';
import { downloadJsonFile } from '@/utils/file-util';
import { useCallback } from 'react';
```

**Functions/Constants** (3): useExportMcp, handleExportMcpJson, data


## Detailed Component Walkthrough

### `useExportMcp`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/use-mcp-request, @/utils/file-util, react

**Related Files in `web/src/pages/profile-setting/mcp/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-export-mcp.ts`, `use-export-mcp_test.ts`