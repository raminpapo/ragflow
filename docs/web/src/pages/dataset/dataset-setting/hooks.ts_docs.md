# File Documentation: hooks.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/hooks.ts`
- **Type**: TypeScript Source Code
- **Size**: 3,610 bytes (3.53 KB)
- **Lines**: 122
- **Words**: 282
- **Characters**: 3,610
- **Last Modified**: 2025-11-19T02:13:24.737587
- **Extension**: `.ts`

## Original Source

```typescript
import { LlmModelType } from '@/constants/knowledge';
import { useSetModalState } from '@/hooks/common-hooks';

import { useSelectLlmOptionsByModelType } from '@/hooks/llm-hooks';
import { useFetchKnowledgeBaseConfiguration } from '@/hooks/use-knowledge-request';
import { useSelectParserList } from '@/hooks/user-setting-hooks';
import kbService from '@/services/knowledge-service';
import { useIsFetching } from '@tanstack/react-query';
import { pick } from 'lodash';
import { useCallback, useEffect, useState } from 'react';
import { UseFormReturn } from 'react-hook-form';
import { useParams, useSearchParams } from 'umi';
import { z } from 'zod';
import { formSchema } from './form-schema';

// The value that does not need to be displayed in the analysis method Select
const HiddenFields = ['email', 'picture', 'audio'];

export function useSelectChunkMethodList() {
  const parserList = useSelectParserList();

  return parserList.filter((x) => !HiddenFields.some((y) => y === x.value));
}

export function useSelectEmbeddingModelOptions() {
  const allOptions = useSelectLlmOptionsByModelType();
  return allOptions[LlmModelType.Embedding];
}

export function useHasParsedDocument(isEdit?: boolean) {
  const { data: knowledgeDetails } = useFetchKnowledgeBaseConfiguration({
    isEdit,
  });
  return knowledgeDetails.chunk_num > 0;
}

export const useFetchKnowledgeConfigurationOnMount = (
  form: UseFormReturn<z.infer<typeof formSchema>, any, undefined>,
) => {
  const { data: knowledgeDetails } = useFetchKnowledgeBaseConfiguration();

  useEffect(() => {
    const parser_config = {
      ...form.formState?.defaultValues?.parser_config,
      ...knowledgeDetails.parser_config,
      raptor: {
        ...form.formState?.defaultValues?.parser_config?.raptor,
        ...knowledgeDetails.parser_config?.raptor,
        use_raptor: true,
      },
      graphrag: {
        ...form.formState?.defaultValues?.parser_config?.graphrag,
        ...knowledgeDetails.parser_config?.graphrag,
        use_graphrag: true,
      },
    };
    const formValues = {
      ...pick({ ...knowledgeDetails, parser_config: parser_config }, [
        'description',
        'name',
        'permission',
        'embd_id',
        'parser_id',
        'language',
        'parser_config',
        'connectors',
        'pagerank',
        'avatar',
      ]),
    } as z.infer<typeof formSchema>;
    form.reset(formValues);
  }, [form, knowledgeDetails]);

  return knowledgeDetails;
};

export const useSelectKnowledgeDetailsLoading = () =>
  useIsFetching({ queryKey: ['fetchKnowledgeDetail'] }) > 0;

export const useRenameKnowledgeTag = () => {
  const [tag, setTag] = useState<string>('');
  const {
    visible: tagRenameVisible,
    hideModal: hideTagRenameModal,
    showModal: showFileRenameModal,
  } = useSetModalState();

  const handleShowTagRenameModal = useCallback(
    (record: string) => {
      setTag(record);
      showFileRenameModal();
    },
    [showFileRenameModal],
  );

  return {
    initialName: tag,
    tagRenameVisible,
    hideTagRenameModal,
    showTagRenameModal: handleShowTagRenameModal,
  };
};

export const useHandleKbEmbedding = () => {
  const { id } = useParams();
  const [searchParams] = useSearchParams();
  const knowledgeBaseId = searchParams.get('id') || id;
  const handleChange = useCallback(
    async ({ embed_id }: { embed_id: string }) => {
      const res = await kbService.checkEmbedding({
        kb_id: knowledgeBaseId,
        embd_id: embed_id,
      });
      return res.data;
    },
    [knowledgeBaseId],
  );
  return {
    handleChange,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset-setting/hooks.ts`.

Contains 0 class(es) and approximately 7 function(s).

## Structure Analysis

**Exports** (7): useSelectChunkMethodList, useSelectEmbeddingModelOptions, useHasParsedDocument, useFetchKnowledgeConfigurationOnMount, useSelectKnowledgeDetailsLoading, useRenameKnowledgeTag, useHandleKbEmbedding
**Imports** (13): @/constants/knowledge, @/hooks/common-hooks, @/hooks/llm-hooks, @/hooks/use-knowledge-request, @/hooks/user-setting-hooks, @/services/knowledge-service, @tanstack/react-query, lodash, react, react-hook-form, umi, zod, ./form-schema

## Detailed Component Breakdown

### Component/Function: `HiddenFields`


## Dependencies & Imports

- `./form-schema`
- `@/constants/knowledge`
- `@/hooks/common-hooks`
- `@/hooks/llm-hooks`
- `@/hooks/use-knowledge-request`
- `@/hooks/user-setting-hooks`
- `@/services/knowledge-service`
- `@tanstack/react-query`
- `lodash`
- `react-hook-form`
- `react`
- `umi`
- `zod`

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

- Potential test files: `web/src/pages/dataset/dataset-setting/hooks.ts`, `web/src/pages/dataset/dataset-setting/hooks.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [hooks.ts_kw.md](./hooks.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.346667*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
