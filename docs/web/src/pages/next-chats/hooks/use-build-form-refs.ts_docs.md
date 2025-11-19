# Documentation: use-build-form-refs.ts

**Path**: `web/src/pages/next-chats/hooks/use-build-form-refs.ts`  
**Lines**: 50  
**Size**: 1235 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import { removeUselessFieldsFromValues } from '@/utils/form';
import { isEmpty } from 'lodash';
import { useCallback, useEffect, useRef } from 'react';

export function useBuildFormRefs(chatBoxIds: string[]) {
  const formRefs = useRef<Record<string, { getFormData: () => any }>>({});

  const setFormRef = (id: string) => (ref: { getFormData: () => any }) => {
    formRefs.current[id] = ref;
  };

  const cleanupFormRefs = useCallback(() => {
    const currentIds = new Set(chatBoxIds);
    Object.keys(formRefs.current).forEach((id) => {
      if (!currentIds.has(id)) {
        delete formRefs.current[id];
      }
    });
  }, [chatBoxIds]);

  const getLLMConfigById = useCallback(
    (chatBoxId?: string) => {
      const llmConfig = chatBoxId
        ? formRefs.current[chatBoxId].getFormData()
        : {};

      return removeUselessFieldsFromValues(llmConfig, '');
    },
    [formRefs],
  );

  const isLLMConfigEmpty = useCallback(
    (chatBoxId?: string) => {
      return isEmpty(getLLMConfigById(chatBoxId)?.llm_id);
    },
    [getLLMConfigById],
  );

  useEffect(() => {
    cleanupFormRefs();
  }, [cleanupFormRefs]);

  return {
    formRefs,
    setFormRef,
    getLLMConfigById,
    isLLMConfigEmpty,
  };
}

```

## Overview

**Imports** (3 total):
```typescript
import { removeUselessFieldsFromValues } from '@/utils/form';
import { isEmpty } from 'lodash';
import { useCallback, useEffect, useRef } from 'react';
```

**Functions/Constants** (8): useBuildFormRefs, formRefs, setFormRef, cleanupFormRefs, currentIds, getLLMConfigById, llmConfig, isLLMConfigEmpty


## Detailed Component Walkthrough

### `useBuildFormRefs`
**Type**: Function/Component
**Parameters**: `chatBoxIds: string[]`

### `setFormRef`
**Type**: Function/Component
**Parameters**: `id: string`


## Dependencies and Relationships

**External Dependencies** (3): @/utils/form, lodash, react

**Related Files in `web/src/pages/next-chats/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-build-form-refs.ts`, `use-build-form-refs_test.ts`