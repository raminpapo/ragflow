# Documentation: hooks.ts

**Path**: `web/src/pages/datasets/hooks.ts`  
**Lines**: 47  
**Size**: 1216 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { useSetModalState } from '@/hooks/common-hooks';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useCreateKnowledge } from '@/hooks/use-knowledge-request';
import { useCallback, useState } from 'react';
export const useSearchKnowledge = () => {
  const [searchString, setSearchString] = useState<string>('');

  const handleInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    setSearchString(e.target.value);
  };
  return {
    searchString,
    handleInputChange,
  };
};

export interface Iknowledge {
  name: string;
  embd_id: string;
  parser_id: string;
}
export const useSaveKnowledge = () => {
  const { visible: visible, hideModal, showModal } = useSetModalState();
  const { loading, createKnowledge } = useCreateKnowledge();
  const { navigateToDataset } = useNavigatePage();

  const onCreateOk = useCallback(
    async (data: Iknowledge) => {
      const ret = await createKnowledge(data);

      if (ret?.code === 0) {
        hideModal();
        navigateToDataset(ret.data.kb_id)();
      }
    },
    [createKnowledge, hideModal, navigateToDataset],
  );

  return {
    loading,
    onCreateOk,
    visible,
    hideModal,
    showModal,
  };
};

```

## Overview

**Imports** (4 total):
```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useNavigatePage } from '@/hooks/logic-hooks/navigate-hooks';
import { useCreateKnowledge } from '@/hooks/use-knowledge-request';
import { useCallback, useState } from 'react';
```

**Interfaces** (1): Iknowledge

**Functions/Constants** (5): useSearchKnowledge, handleInputChange, useSaveKnowledge, onCreateOk, ret


## Detailed Component Walkthrough

### `useSearchKnowledge`
**Type**: Function/Component

### `handleInputChange`
**Type**: Function/Component
**Parameters**: `e: React.ChangeEvent<HTMLInputElement>`

### `useSaveKnowledge`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (4): @/hooks/common-hooks, @/hooks/logic-hooks/navigate-hooks, @/hooks/use-knowledge-request, react

**Related Files in `web/src/pages/datasets/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_hooks.ts`, `hooks_test.ts`