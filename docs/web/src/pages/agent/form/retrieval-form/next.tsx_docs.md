# File Documentation: next.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/retrieval-form/next.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,468 bytes (4.36 KB)
- **Lines**: 140
- **Words**: 355
- **Characters**: 4,468
- **Last Modified**: 2025-11-19T02:13:24.629586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Collapse } from '@/components/collapse';
import { CrossLanguageFormField } from '@/components/cross-language-form-field';
import { FormContainer } from '@/components/form-container';
import { KnowledgeBaseFormField } from '@/components/knowledge-base-item';
import {
  MetadataFilter,
  MetadataFilterSchema,
} from '@/components/metadata-filter';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { RerankFormFields } from '@/components/rerank';
import { SimilaritySliderFormField } from '@/components/similarity-slider';
import { TOCEnhanceFormField } from '@/components/toc-enhance-form-field';
import { TopNFormField } from '@/components/top-n-item';
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Textarea } from '@/components/ui/textarea';
import { UseKnowledgeGraphFormField } from '@/components/use-knowledge-graph-item';
import { zodResolver } from '@hookform/resolvers/zod';
import { memo, useMemo } from 'react';
import { useForm, useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { z } from 'zod';
import { initialRetrievalValues } from '../../constant';
import { useWatchFormChange } from '../../hooks/use-watch-form-change';
import { INextOperatorForm } from '../../interface';
import { FormWrapper } from '../components/form-wrapper';
import { Output } from '../components/output';
import { PromptEditor } from '../components/prompt-editor';
import { useValues } from './use-values';

export const RetrievalPartialSchema = {
  similarity_threshold: z.coerce.number(),
  keywords_similarity_weight: z.coerce.number(),
  top_n: z.coerce.number(),
  top_k: z.coerce.number(),
  kb_ids: z.array(z.string()),
  rerank_id: z.string(),
  empty_response: z.string(),
  cross_languages: z.array(z.string()),
  use_kg: z.boolean(),
  toc_enhance: z.boolean(),
  ...MetadataFilterSchema,
};

export const FormSchema = z.object({
  query: z.string().optional(),
  ...RetrievalPartialSchema,
});

export function EmptyResponseField() {
  const { t } = useTranslation();
  const form = useFormContext();

  return (
    <FormField
      control={form.control}
      name="empty_response"
      render={({ field }) => (
        <FormItem>
          <FormLabel tooltip={t('chat.emptyResponseTip')}>
            {t('chat.emptyResponse')}
          </FormLabel>
          <FormControl>
            <Textarea
              placeholder={t('common.namePlaceholder')}
              {...field}
              autoComplete="off"
              rows={4}
            />
          </FormControl>
          <FormMessage />
        </FormItem>
      )}
    />
  );
}

function RetrievalForm({ node }: INextOperatorForm) {
  const { t } = useTranslation();

  const outputList = useMemo(() => {
    return [
      {
        title: 'formalized_content',
        type: initialRetrievalValues.outputs.formalized_content.type,
      },
      {
        title: 'json',
        type: initialRetrievalValues.outputs.json.type,
      },
    ];
  }, []);

  const defaultValues = useValues(node);

  const form = useForm({
    defaultValues: defaultValues,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(node?.id, form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <RAGFlowFormItem name="query" label={t('flow.query')}>
            <PromptEditor></PromptEditor>
          </RAGFlowFormItem>
          <KnowledgeBaseFormField showVariable></KnowledgeBaseFormField>
        </FormContainer>
        <Collapse title={<div>{t('flow.advancedSettings')}</div>}>
          <FormContainer>
            <SimilaritySliderFormField
              vectorSimilarityWeightName="keywords_similarity_weight"
              isTooltipShown
            ></SimilaritySliderFormField>
            <TopNFormField></TopNFormField>
            <RerankFormFields></RerankFormFields>
            <MetadataFilter canReference></MetadataFilter>
            <EmptyResponseField></EmptyResponseField>
            <CrossLanguageFormField name="cross_languages"></CrossLanguageFormField>
            <UseKnowledgeGraphFormField name="use_kg"></UseKnowledgeGraphFormField>
            <TOCEnhanceFormField name="toc_enhance"></TOCEnhanceFormField>
          </FormContainer>
        </Collapse>
        <Output list={outputList}></Output>
      </FormWrapper>
    </Form>
  );
}

export default memo(RetrievalForm);

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/retrieval-form/next.tsx`.

Contains 0 class(es) and approximately 2 function(s).

## Structure Analysis

**Exports** (4): RetrievalPartialSchema, FormSchema, EmptyResponseField, memo
**Imports** (23): @/components/collapse, @/components/cross-language-form-field, @/components/form-container, @/components/knowledge-base-item, @/components/ragflow-form, @/components/rerank, @/components/similarity-slider, @/components/toc-enhance-form-field, @/components/top-n-item, @/components/ui/textarea, @/components/use-knowledge-graph-item, @hookform/resolvers/zod, react, react-hook-form, react-i18next, zod, ../../constant, ../../hooks/use-watch-form-change, ../../interface, ../components/form-wrapper

## Detailed Component Breakdown

### Component/Function: `RetrievalPartialSchema`

### Component/Function: `FormSchema`

### Component/Function: `EmptyResponseField`

### Component/Function: `RetrievalForm`


## Dependencies & Imports

- `../../constant`
- `../../hooks/use-watch-form-change`
- `../../interface`
- `../components/form-wrapper`
- `../components/output`
- `../components/prompt-editor`
- `./use-values`
- `@/components/collapse`
- `@/components/cross-language-form-field`
- `@/components/form-container`
- `@/components/knowledge-base-item`
- `@/components/ragflow-form`
- `@/components/rerank`
- `@/components/similarity-slider`
- `@/components/toc-enhance-form-field`
- `@/components/top-n-item`
- `@/components/ui/textarea`
- `@/components/use-knowledge-graph-item`
- `@hookform/resolvers/zod`
- `react-hook-form`
- `react-i18next`
- `react`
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

- Potential test files: `web/src/pages/agent/form/retrieval-form/next.tsx`, `web/src/pages/agent/form/retrieval-form/next.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

23 keywords identified. See [next.tsx_kw.md](./next.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.257548*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
