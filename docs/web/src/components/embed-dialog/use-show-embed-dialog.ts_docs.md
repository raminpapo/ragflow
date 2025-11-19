# File Documentation: use-show-embed-dialog.ts

## File Metadata
- **Path**: `web/src/components/embed-dialog/use-show-embed-dialog.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,223 bytes (2.17 KB)
- **Lines**: 88
- **Words**: 176
- **Characters**: 2,223
- **Last Modified**: 2025-11-19T02:13:24.404584
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState, useTranslate } from '@/hooks/common-hooks';
import { useFetchManualSystemTokenList } from '@/hooks/user-setting-hooks';
import { useCallback } from 'react';
import message from '../ui/message';

export const useShowTokenEmptyError = () => {
  const { t } = useTranslate('chat');

  const showTokenEmptyError = useCallback(() => {
    message.error(t('tokenError'));
  }, [t]);
  return { showTokenEmptyError };
};

export const useShowBetaEmptyError = () => {
  const { t } = useTranslate('chat');

  const showBetaEmptyError = useCallback(() => {
    message.error(t('betaError'));
  }, [t]);
  return { showBetaEmptyError };
};

export const useFetchTokenListBeforeOtherStep = () => {
  const { showTokenEmptyError } = useShowTokenEmptyError();
  const { showBetaEmptyError } = useShowBetaEmptyError();

  const { data: tokenList, fetchSystemTokenList } =
    useFetchManualSystemTokenList();

  let token = '',
    beta = '';

  if (Array.isArray(tokenList) && tokenList.length > 0) {
    token = tokenList[0].token;
    beta = tokenList[0].beta;
  }

  token =
    Array.isArray(tokenList) && tokenList.length > 0 ? tokenList[0].token : '';

  const handleOperate = useCallback(async () => {
    const ret = await fetchSystemTokenList();
    const list = ret;
    if (Array.isArray(list) && list.length > 0) {
      if (!list[0].beta) {
        showBetaEmptyError();
        return false;
      }
      return list[0]?.token;
    } else {
      showTokenEmptyError();
      return false;
    }
  }, [fetchSystemTokenList, showBetaEmptyError, showTokenEmptyError]);

  return {
    token,
    beta,
    handleOperate,
  };
};

export const useShowEmbedModal = () => {
  const {
    visible: embedVisible,
    hideModal: hideEmbedModal,
    showModal: showEmbedModal,
  } = useSetModalState();

  const { handleOperate, token, beta } = useFetchTokenListBeforeOtherStep();

  const handleShowEmbedModal = useCallback(async () => {
    const succeed = await handleOperate();
    if (succeed) {
      showEmbedModal();
    }
  }, [handleOperate, showEmbedModal]);

  return {
    showEmbedModal: handleShowEmbedModal,
    hideEmbedModal,
    embedVisible,
    embedToken: token,
    beta,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/components/embed-dialog/use-show-embed-dialog.ts`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (4): useShowTokenEmptyError, useShowBetaEmptyError, useFetchTokenListBeforeOtherStep, useShowEmbedModal
**Imports** (4): @/hooks/common-hooks, @/hooks/user-setting-hooks, react, ../ui/message

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../ui/message`
- `@/hooks/common-hooks`
- `@/hooks/user-setting-hooks`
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

- Potential test files: `web/src/components/embed-dialog/use-show-embed-dialog.ts`, `web/src/components/embed-dialog/use-show-embed-dialog.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [use-show-embed-dialog.ts_kw.md](./use-show-embed-dialog.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.002022*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
