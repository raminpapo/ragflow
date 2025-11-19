# File Documentation: use-import-mcp.ts

## File Metadata
- **Path**: `web/src/pages/profile-setting/mcp/use-import-mcp.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,052 bytes (2.00 KB)
- **Lines**: 74
- **Words**: 177
- **Characters**: 2,052
- **Last Modified**: 2025-11-19T02:13:24.802588
- **Extension**: `.ts`

## Original Source

```typescript
import message from '@/components/ui/message';
import { FileMimeType } from '@/constants/common';
import { useSetModalState } from '@/hooks/common-hooks';
import { useImportMcpServer } from '@/hooks/use-mcp-request';
import { isEmpty } from 'lodash';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';

const ServerEntrySchema = z.object({
  authorization_token: z.string().optional(),
  name: z.string().optional(),
  tool_configuration: z.object({}).passthrough().optional(),
  type: z.string(),
  url: z.string().url(),
});

const McpConfigSchema = z.object({
  mcpServers: z.record(ServerEntrySchema),
});

export const useImportMcp = () => {
  const {
    visible: importVisible,
    hideModal: hideImportModal,
    showModal: showImportModal,
  } = useSetModalState();
  const { t } = useTranslation();
  const { importMcpServer, loading } = useImportMcpServer();

  const onImportOk = useCallback(
    async ({ fileList }: { fileList: File[] }) => {
      if (fileList.length > 0) {
        const file = fileList[0];
        if (file.type !== FileMimeType.Json) {
          message.error(t('flow.jsonUploadTypeErrorMessage'));
          return;
        }

        const mcpStr = await file.text();
        const errorMessage = t('flow.jsonUploadContentErrorMessage');
        try {
          const mcp = JSON.parse(mcpStr);
          try {
            McpConfigSchema.parse(mcp);
          } catch (error) {
            message.error('Incorrect data format');
            return;
          }
          if (mcpStr && !isEmpty(mcp)) {
            const ret = await importMcpServer(mcp);
            if (ret.code === 0) {
              hideImportModal();
            }
          } else {
            message.error(errorMessage);
          }
        } catch (error) {
          message.error(errorMessage);
        }
      }
    },
    [hideImportModal, importMcpServer, t],
  );

  return {
    importVisible,
    showImportModal,
    hideImportModal,
    onImportOk,
    loading,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/profile-setting/mcp/use-import-mcp.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useImportMcp
**Imports** (8): @/components/ui/message, @/constants/common, @/hooks/common-hooks, @/hooks/use-mcp-request, lodash, react, react-i18next, zod

## Detailed Component Breakdown

### Component/Function: `ServerEntrySchema`

### Component/Function: `McpConfigSchema`


## Dependencies & Imports

- `@/components/ui/message`
- `@/constants/common`
- `@/hooks/common-hooks`
- `@/hooks/use-mcp-request`
- `lodash`
- `react-i18next`
- `react`
- `zod`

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

- Potential test files: `web/src/pages/profile-setting/mcp/use-import-mcp.ts`, `web/src/pages/profile-setting/mcp/use-import-mcp.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [use-import-mcp.ts_kw.md](./use-import-mcp.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.998087*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
