# File Documentation: use-run-dataflow.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-run-dataflow.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,679 bytes (1.64 KB)
- **Lines**: 56
- **Words**: 158
- **Characters**: 1,679
- **Last Modified**: 2025-11-19T02:13:24.666587
- **Extension**: `.ts`

## Original Source

```typescript
import message from '@/components/ui/message';
import { useSendMessageBySSE } from '@/hooks/use-send-message';
import api from '@/utils/api';
import { get } from 'lodash';
import { useCallback, useState } from 'react';
import { useParams } from 'umi';
import { UseFetchLogReturnType } from './use-fetch-pipeline-log';
import { useSaveGraph } from './use-save-graph';

export function useRunDataflow({
  showLogSheet,
  setMessageId,
}: {
  showLogSheet: () => void;
} & Pick<UseFetchLogReturnType, 'setMessageId'>) {
  const { send } = useSendMessageBySSE(api.runCanvas);
  const { id } = useParams();
  const { saveGraph, loading } = useSaveGraph();
  const [uploadedFileData, setUploadedFileData] =
    useState<Record<string, any>>();

  const run = useCallback(
    async (fileResponseData: Record<string, any>) => {
      const saveRet = await saveGraph();
      const success = saveRet?.code === 0;
      if (!success) return;

      showLogSheet();
      const res = await send({
        id,
        query: '',
        session_id: null,
        files: [fileResponseData.file],
      });

      if (res && res?.response.status === 200 && get(res, 'data.code') === 0) {
        // fetch canvas
        setUploadedFileData(fileResponseData.file);
        const msgId = get(res, 'data.data.message_id');
        if (msgId) {
          setMessageId(msgId);
        }

        return msgId;
      } else {
        message.error(get(res, 'data.message', ''));
      }
    },
    [id, saveGraph, send, setMessageId, setUploadedFileData, showLogSheet],
  );

  return { run, loading: loading, uploadedFileData };
}

export type RunDataflowType = ReturnType<typeof useRunDataflow>;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-run-dataflow.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): useRunDataflow, type
**Imports** (8): @/components/ui/message, @/hooks/use-send-message, @/utils/api, lodash, react, umi, ./use-fetch-pipeline-log, ./use-save-graph

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./use-fetch-pipeline-log`
- `./use-save-graph`
- `@/components/ui/message`
- `@/hooks/use-send-message`
- `@/utils/api`
- `lodash`
- `react`
- `umi`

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

- Potential test files: `web/src/pages/agent/hooks/use-run-dataflow.ts`, `web/src/pages/agent/hooks/use-run-dataflow.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [use-run-dataflow.ts_kw.md](./use-run-dataflow.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.604191*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
