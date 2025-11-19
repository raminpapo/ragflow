# File Documentation: use-send-shared-message.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-send-shared-message.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,901 bytes (2.83 KB)
- **Lines**: 109
- **Words**: 238
- **Characters**: 2,901
- **Last Modified**: 2025-11-19T02:13:24.667587
- **Extension**: `.ts`

## Original Source

```typescript
import { SharedFrom } from '@/constants/chat';
import { useSetModalState } from '@/hooks/common-hooks';
import { useFetchExternalAgentInputs } from '@/hooks/use-agent-request';
import { IEventList } from '@/hooks/use-send-message';
import {
  buildRequestBody,
  useSendAgentMessage,
} from '@/pages/agent/chat/use-send-agent-message';
import { isEmpty } from 'lodash';
import trim from 'lodash/trim';
import { useCallback, useEffect, useRef, useState } from 'react';
import { useSearchParams } from 'umi';
import { AgentDialogueMode } from '../constant';

export const useSendButtonDisabled = (value: string) => {
  return trim(value) === '';
};

export const useGetSharedChatSearchParams = () => {
  const [searchParams] = useSearchParams();
  const data_prefix = 'data_';
  const data = Object.fromEntries(
    searchParams
      .entries()
      .filter(([key]) => key.startsWith(data_prefix))
      .map(([key, value]) => [key.replace(data_prefix, ''), value]),
  );
  return {
    from: searchParams.get('from') as SharedFrom,
    sharedId: searchParams.get('shared_id'),
    locale: searchParams.get('locale'),
    data: data,
    visibleAvatar: searchParams.get('visible_avatar')
      ? searchParams.get('visible_avatar') !== '1'
      : true,
  };
};

export const useSendNextSharedMessage = (
  addEventList: (data: IEventList, messageId: string) => void,
) => {
  const { from, sharedId: conversationId } = useGetSharedChatSearchParams();
  const url = `/api/v1/${from === SharedFrom.Agent ? 'agentbots' : 'chatbots'}/${conversationId}/completions`;
  const { data: inputsData } = useFetchExternalAgentInputs();

  const [params, setParams] = useState<any[]>([]);
  const sendedTaskMessage = useRef<boolean>(false);

  const isTaskMode = inputsData.mode === AgentDialogueMode.Task;

  const {
    visible: parameterDialogVisible,
    hideModal: hideParameterDialog,
    showModal: showParameterDialog,
  } = useSetModalState();

  const ret = useSendAgentMessage({
    url,
    addEventList,
    beginParams: params,
    isShared: true,
    isTaskMode,
  });

  const ok = useCallback(
    (params: any[]) => {
      if (isTaskMode) {
        const msgBody = buildRequestBody('');

        ret.sendMessage({
          message: msgBody,
          beginInputs: params,
        });
      } else {
        setParams(params);
      }

      hideParameterDialog();
    },
    [hideParameterDialog, isTaskMode, ret],
  );

  const runTask = useCallback(() => {
    if (
      isTaskMode &&
      isEmpty(inputsData?.inputs) &&
      !sendedTaskMessage.current
    ) {
      ok([]);
      sendedTaskMessage.current = true;
    }
  }, [inputsData?.inputs, isTaskMode, ok]);

  useEffect(() => {
    runTask();
  }, [runTask]);

  return {
    ...ret,
    hasError: false,
    parameterDialogVisible,
    inputsData,
    isTaskMode,
    hideParameterDialog,
    showParameterDialog,
    ok,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-send-shared-message.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (3): useSendButtonDisabled, useGetSharedChatSearchParams, useSendNextSharedMessage
**Imports** (9): @/constants/chat, @/hooks/common-hooks, @/hooks/use-agent-request, @/hooks/use-send-message, lodash, lodash/trim, react, umi, ../constant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../constant`
- `@/constants/chat`
- `@/hooks/common-hooks`
- `@/hooks/use-agent-request`
- `@/hooks/use-send-message`
- `lodash/trim`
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

- Potential test files: `web/src/pages/agent/hooks/use-send-shared-message.ts`, `web/src/pages/agent/hooks/use-send-shared-message.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

14 keywords identified. See [use-send-shared-message.ts_kw.md](./use-send-shared-message.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.611871*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
