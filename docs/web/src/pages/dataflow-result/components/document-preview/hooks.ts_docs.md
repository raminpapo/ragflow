# File Documentation: hooks.ts

## File Metadata
- **Path**: `web/src/pages/dataflow-result/components/document-preview/hooks.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,922 bytes (1.88 KB)
- **Lines**: 61
- **Words**: 172
- **Characters**: 1,922
- **Last Modified**: 2025-11-19T02:13:24.719587
- **Extension**: `.ts`

## Original Source

```typescript
import { useGetKnowledgeSearchParams } from '@/hooks/route-hook';
import api, { api_host } from '@/utils/api';
import { useSize } from 'ahooks';
import { CustomTextRenderer } from 'node_modules/react-pdf/dist/esm/shared/types';
import { useCallback, useEffect, useMemo, useState } from 'react';
import { useGetPipelineResultSearchParams } from '../../hooks';

export const useDocumentResizeObserver = () => {
  const [containerWidth, setContainerWidth] = useState<number>();
  const [containerRef, setContainerRef] = useState<HTMLElement | null>(null);
  const size = useSize(containerRef);

  const onResize = useCallback((width?: number) => {
    if (width) {
      setContainerWidth(width);
    }
  }, []);

  useEffect(() => {
    onResize(size?.width);
  }, [size?.width, onResize]);

  return { containerWidth, setContainerRef };
};

function highlightPattern(text: string, pattern: string, pageNumber: number) {
  if (pageNumber === 2) {
    return `<mark>${text}</mark>`;
  }
  if (text.trim() !== '' && pattern.match(text)) {
    // return pattern.replace(text, (value) => `<mark>${value}</mark>`);
    return `<mark>${text}</mark>`;
  }
  return text.replace(pattern, (value) => `<mark>${value}</mark>`);
}

export const useHighlightText = (searchText: string = '') => {
  const textRenderer: CustomTextRenderer = useCallback(
    (textItem) => {
      return highlightPattern(textItem.str, searchText, textItem.pageNumber);
    },
    [searchText],
  );

  return textRenderer;
};

export const useGetDocumentUrl = (isAgent: boolean) => {
  const { documentId } = useGetKnowledgeSearchParams();
  const { createdBy, documentId: id } = useGetPipelineResultSearchParams();

  const url = useMemo(() => {
    if (isAgent) {
      return api.downloadFile + `?id=${id}&created_by=${createdBy}`;
    }
    return `${api_host}/document/get/${documentId}`;
  }, [createdBy, documentId, id, isAgent]);

  return url;
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataflow-result/components/document-preview/hooks.ts`.

Contains 0 class(es) and approximately 4 function(s).

## Structure Analysis

**Exports** (3): useDocumentResizeObserver, useHighlightText, useGetDocumentUrl
**Imports** (6): @/hooks/route-hook, @/utils/api, ahooks, node_modules/react-pdf/dist/esm/shared/types, react, ../../hooks

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../../hooks`
- `@/hooks/route-hook`
- `@/utils/api`
- `ahooks`
- `node_modules/react-pdf/dist/esm/shared/types`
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

- Potential test files: `web/src/pages/dataflow-result/components/document-preview/hooks.ts`, `web/src/pages/dataflow-result/components/document-preview/hooks.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

8 keywords identified. See [hooks.ts_kw.md](./hooks.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.131187*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
