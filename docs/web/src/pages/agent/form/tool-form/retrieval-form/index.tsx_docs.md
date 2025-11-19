# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/pages/agent/form/tool-form/retrieval-form/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,578 bytes (2.52 KB)
- **Lines**: 68
- **Words**: 199
- **Characters**: 2,578
- **Last Modified**: 2025-11-19T02:13:24.645586
- **Extension**: `.tsx`

## Original Source

```tsx
import { Collapse } from '@/components/collapse';
import { CrossLanguageFormField } from '@/components/cross-language-form-field';
import { FormContainer } from '@/components/form-container';
import { KnowledgeBaseFormField } from '@/components/knowledge-base-item';
import { MetadataFilter } from '@/components/metadata-filter';
import { RerankFormFields } from '@/components/rerank';
import { SimilaritySliderFormField } from '@/components/similarity-slider';
import { TOCEnhanceFormField } from '@/components/toc-enhance-form-field';
import { TopNFormField } from '@/components/top-n-item';
import { Form } from '@/components/ui/form';
import { UseKnowledgeGraphFormField } from '@/components/use-knowledge-graph-item';
import { zodResolver } from '@hookform/resolvers/zod';
import { t } from 'i18next';
import { useForm } from 'react-hook-form';
import { z } from 'zod';
import { DescriptionField } from '../../components/description-field';
import { FormWrapper } from '../../components/form-wrapper';
import {
  EmptyResponseField,
  RetrievalPartialSchema,
} from '../../retrieval-form/next';
import { useValues } from '../use-values';
import { useWatchFormChange } from '../use-watch-change';

export const FormSchema = z.object({
  ...RetrievalPartialSchema,
  description: z.string().optional(),
});

const RetrievalForm = () => {
  const defaultValues = useValues();

  const form = useForm({
    defaultValues: defaultValues,
    resolver: zodResolver(FormSchema),
  });

  useWatchFormChange(form);

  return (
    <Form {...form}>
      <FormWrapper>
        <FormContainer>
          <DescriptionField></DescriptionField>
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
      </FormWrapper>
    </Form>
  );
};

export default RetrievalForm;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/form/tool-form/retrieval-form/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): FormSchema, RetrievalForm
**Imports** (19): @/components/collapse, @/components/cross-language-form-field, @/components/form-container, @/components/knowledge-base-item, @/components/metadata-filter, @/components/rerank, @/components/similarity-slider, @/components/toc-enhance-form-field, @/components/top-n-item, @/components/ui/form, @/components/use-knowledge-graph-item, @hookform/resolvers/zod, i18next, react-hook-form, zod, ../../components/description-field, ../../components/form-wrapper, ../use-values, ../use-watch-change

## Detailed Component Breakdown

### Component/Function: `FormSchema`

### Component/Function: `RetrievalForm`


## Dependencies & Imports

- `../../components/description-field`
- `../../components/form-wrapper`
- `../use-values`
- `../use-watch-change`
- `@/components/collapse`
- `@/components/cross-language-form-field`
- `@/components/form-container`
- `@/components/knowledge-base-item`
- `@/components/metadata-filter`
- `@/components/rerank`
- `@/components/similarity-slider`
- `@/components/toc-enhance-form-field`
- `@/components/top-n-item`
- `@/components/ui/form`
- `@/components/use-knowledge-graph-item`
- `@hookform/resolvers/zod`
- `i18next`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/form/tool-form/retrieval-form/index.tsx`, `web/src/pages/agent/form/tool-form/retrieval-form/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

15 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.381700*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
