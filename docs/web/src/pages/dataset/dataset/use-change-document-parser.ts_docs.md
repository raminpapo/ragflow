# File Documentation: use-change-document-parser.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/use-change-document-parser.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,690 bytes (1.65 KB)
- **Lines**: 56
- **Words**: 112
- **Characters**: 1,690
- **Last Modified**: 2025-11-19T02:13:24.746588
- **Extension**: `.ts`

## Original Source

```typescript
import { useSetModalState } from '@/hooks/common-hooks';
import { useSetDocumentParser } from '@/hooks/use-document-request';
import { IDocumentInfo } from '@/interfaces/database/document';
import { IChangeParserRequestBody } from '@/interfaces/request/document';
import { useCallback, useState } from 'react';

export const useChangeDocumentParser = () => {
  const { setDocumentParser, loading } = useSetDocumentParser();
  const [record, setRecord] = useState<IDocumentInfo>({} as IDocumentInfo);

  const {
    visible: changeParserVisible,
    hideModal: hideChangeParserModal,
    showModal: showChangeParserModal,
  } = useSetModalState();

  const onChangeParserOk = useCallback(
    async (parserConfigInfo: IChangeParserRequestBody) => {
      if (record?.id) {
        const ret = await setDocumentParser({
          parserId: parserConfigInfo.parser_id,
          pipelineId: parserConfigInfo.pipeline_id,
          documentId: record?.id,
          parserConfig: parserConfigInfo.parser_config,
        });
        if (ret === 0) {
          hideChangeParserModal();
        }
      }
    },
    [record?.id, setDocumentParser, hideChangeParserModal],
  );

  const handleShowChangeParserModal = useCallback(
    (row: IDocumentInfo) => {
      setRecord(row);
      showChangeParserModal();
    },
    [showChangeParserModal],
  );

  return {
    changeParserLoading: loading,
    onChangeParserOk,
    changeParserVisible,
    hideChangeParserModal,
    showChangeParserModal: handleShowChangeParserModal,
    changeParserRecord: record,
  };
};

export type UseChangeDocumentParserShowType = Pick<
  ReturnType<typeof useChangeDocumentParser>,
  'showChangeParserModal'
>;

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset/use-change-document-parser.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): useChangeDocumentParser, type
**Imports** (5): @/hooks/common-hooks, @/hooks/use-document-request, @/interfaces/database/document, @/interfaces/request/document, react

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/hooks/common-hooks`
- `@/hooks/use-document-request`
- `@/interfaces/database/document`
- `@/interfaces/request/document`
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

- Potential test files: `web/src/pages/dataset/dataset/use-change-document-parser.ts`, `web/src/pages/dataset/dataset/use-change-document-parser.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

7 keywords identified. See [use-change-document-parser.ts_kw.md](./use-change-document-parser.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.438034*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
