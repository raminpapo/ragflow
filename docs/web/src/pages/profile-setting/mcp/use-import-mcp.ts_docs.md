# Documentation: use-import-mcp.ts

**Path**: `web/src/pages/profile-setting/mcp/use-import-mcp.ts`  
**Lines**: 74  
**Size**: 2052 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (13 total):
```typescript
import message from '@/components/ui/message';
import { FileMimeType } from '@/constants/common';
import { useSetModalState } from '@/hooks/common-hooks';
import { useImportMcpServer } from '@/hooks/use-mcp-request';
import { isEmpty } from 'lodash';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
    visible: importVisible,
  const { importMcpServer, loading } = useImportMcpServer();
            const ret = await importMcpServer(mcp);
    [hideImportModal, importMcpServer, t],
    importVisible,
```

**Functions/Constants** (9): ServerEntrySchema, McpConfigSchema, useImportMcp, onImportOk, file, mcpStr, errorMessage, mcp, ret


## Detailed Component Walkthrough

### `useImportMcp`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (8): @/components/ui/message, @/constants/common, @/hooks/common-hooks, @/hooks/use-mcp-request, lodash, react, react-i18next, zod

**Related Files in `web/src/pages/profile-setting/mcp/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-import-mcp.ts`, `use-import-mcp_test.ts`