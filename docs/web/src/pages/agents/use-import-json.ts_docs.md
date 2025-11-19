# File Documentation: use-import-json.ts

## File Metadata
- **Path**: `web/src/pages/agents/use-import-json.ts`
- **Type**: TypeScript Source Code
- **Size**: 2,614 bytes (2.55 KB)
- **Lines**: 84
- **Words**: 215
- **Characters**: 2,614
- **Last Modified**: 2025-11-19T02:13:24.684587
- **Extension**: `.ts`

## Original Source

```typescript
import { useToast } from '@/components/hooks/use-toast';
import message from '@/components/ui/message';
import { AgentCategory, DataflowOperator } from '@/constants/agent';
import { FileMimeType } from '@/constants/common';
import { useSetModalState } from '@/hooks/common-hooks';
import { EmptyDsl, useSetAgent } from '@/hooks/use-agent-request';
import { Node } from '@xyflow/react';
import isEmpty from 'lodash/isEmpty';
import { useCallback } from 'react';
import { useTranslation } from 'react-i18next';
import { DataflowEmptyDsl } from './hooks/use-create-agent';
import { FormSchemaType } from './upload-agent-dialog/upload-agent-form';

function hasNode(nodes: Node[], operator: DataflowOperator) {
  return nodes.some((x) => x.data.label === operator);
}

export const useHandleImportJsonFile = () => {
  const {
    visible: fileUploadVisible,
    hideModal: hideFileUploadModal,
    showModal: showFileUploadModal,
  } = useSetModalState();
  const { t } = useTranslation();
  const { toast } = useToast();
  const { loading, setAgent } = useSetAgent();

  const onFileUploadOk = useCallback(
    async ({ fileList, name }: FormSchemaType) => {
      if (fileList.length > 0) {
        const file = fileList[0];
        if (file.type !== FileMimeType.Json) {
          toast({ title: t('flow.jsonUploadTypeErrorMessage') });
          return;
        }

        const graphStr = await file.text();
        const errorMessage = t('flow.jsonUploadContentErrorMessage');
        try {
          const graph = JSON.parse(graphStr);
          if (graphStr && !isEmpty(graph) && Array.isArray(graph?.nodes)) {
            const nodes: Node[] = graph.nodes;

            let isAgent = true;

            if (
              hasNode(nodes, DataflowOperator.Begin) &&
              hasNode(nodes, DataflowOperator.Parser)
            ) {
              isAgent = false;
            }

            const dsl = isAgent
              ? { ...EmptyDsl, graph }
              : { ...DataflowEmptyDsl, graph };

            setAgent({
              title: name,
              dsl,
              canvas_category: isAgent
                ? AgentCategory.AgentCanvas
                : AgentCategory.DataflowCanvas,
            });
            hideFileUploadModal();
          } else {
            message.error(errorMessage);
          }
        } catch (error) {
          message.error(errorMessage);
        }
      }
    },
    [hideFileUploadModal, setAgent, t, toast],
  );

  return {
    fileUploadVisible,
    handleImportJson: showFileUploadModal,
    hideFileUploadModal,
    onFileUploadOk,
    loading,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agents/use-import-json.ts`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (1): useHandleImportJsonFile
**Imports** (12): @/components/hooks/use-toast, @/components/ui/message, @/constants/agent, @/constants/common, @/hooks/common-hooks, @/hooks/use-agent-request, @xyflow/react, lodash/isEmpty, react, react-i18next, ./hooks/use-create-agent, ./upload-agent-dialog/upload-agent-form

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./hooks/use-create-agent`
- `./upload-agent-dialog/upload-agent-form`
- `@/components/hooks/use-toast`
- `@/components/ui/message`
- `@/constants/agent`
- `@/constants/common`
- `@/hooks/common-hooks`
- `@/hooks/use-agent-request`
- `@xyflow/react`
- `lodash/isEmpty`
- `react-i18next`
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

- Potential test files: `web/src/pages/agents/use-import-json.ts`, `web/src/pages/agents/use-import-json.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

17 keywords identified. See [use-import-json.ts_kw.md](./use-import-json.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.828454*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
