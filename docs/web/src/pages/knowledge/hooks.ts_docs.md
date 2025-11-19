# File Documentation: hooks.ts

## File Metadata
- **Path**: `web/src/pages/knowledge/hooks.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,200 bytes (1.17 KB)
- **Lines**: 48
- **Words**: 96
- **Characters**: 1,200
- **Last Modified**: 2025-11-19T02:13:24.773588
- **Extension**: `.ts`

## Original Source

```typescript
import { KnowledgeRouteKey } from '@/constants/knowledge';
import { useSetModalState } from '@/hooks/common-hooks';
import { useCreateKnowledge } from '@/hooks/knowledge-hooks';
import { useCallback, useState } from 'react';
import { useNavigate } from 'umi';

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

export const useSaveKnowledge = () => {
  const { visible: visible, hideModal, showModal } = useSetModalState();
  const { loading, createKnowledge } = useCreateKnowledge();
  const navigate = useNavigate();

  const onCreateOk = useCallback(
    async (name: string) => {
      const ret = await createKnowledge({
        name,
      });

      if (ret?.code === 0) {
        hideModal();
        navigate(
          `/knowledge/${KnowledgeRouteKey.Configuration}?id=${ret.data.kb_id}`,
        );
      }
    },
    [createKnowledge, hideModal, navigate],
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/knowledge/hooks.ts`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (2): useSearchKnowledge, useSaveKnowledge
**Imports** (5): @/constants/knowledge, @/hooks/common-hooks, @/hooks/knowledge-hooks, react, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/knowledge`
- `@/hooks/common-hooks`
- `@/hooks/knowledge-hooks`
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

- Potential test files: `web/src/pages/knowledge/hooks.ts`, `web/src/pages/knowledge/hooks.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [hooks.ts_kw.md](./hooks.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.717361*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
