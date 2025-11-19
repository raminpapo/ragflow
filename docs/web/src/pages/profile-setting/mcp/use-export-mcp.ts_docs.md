# File Documentation: use-export-mcp.ts

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/use-export-mcp.ts`
- **Type**: TypeScript Source Code
- **Size**: 532 bytes (0.52 KB)
- **Lines**: 22
- **Words**: 46
- **Characters**: 532
- **Last Modified**: 2025-11-19T02:13:24.801588
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/profile-setting/mcp/use-export-mcp.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useExportMcp
**Imports** (3): @/hooks/use-mcp-request, @/utils/file-util, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/use-mcp-request`
- `@/utils/file-util`
- `react`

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

- Potential test files: `web/src/pages/profile-setting/mcp/use-export-mcp.ts`, `web/src/pages/profile-setting/mcp/use-export-mcp.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [use-export-mcp.ts_kw.md](./use-export-mcp.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.995053*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
