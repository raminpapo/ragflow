# File Documentation: chat-prompt-engine.tsx

## File Metadata
- **Path**: `web/src/pages/next-chats/chat/app-settings/chat-prompt-engine.tsx`
- **Type**: TypeScript React Component
- **Size**: 2,106 bytes (2.06 KB)
- **Lines**: 64
- **Words**: 160
- **Characters**: 2,106
- **Last Modified**: 2025-11-19T02:13:24.780588
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { CrossLanguageFormField } from '@/components/cross-language-form-field';
import { RerankFormFields } from '@/components/rerank';
import { SimilaritySliderFormField } from '@/components/similarity-slider';
import { SwitchFormField } from '@/components/switch-fom-field';
import { TopNFormField } from '@/components/top-n-item';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Textarea } from '@/components/ui/textarea';
import { UseKnowledgeGraphFormField } from '@/components/use-knowledge-graph-item';
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext } from 'react-hook-form';
import { DynamicVariableForm } from './dynamic-variable';

export function ChatPromptEngine() {
  const { t } = useTranslate('chat');
  const form = useFormContext();

  return (
    <div className="space-y-8">
      <FormField
        control={form.control}
        name="prompt_config.system"
        render={({ field }) => (
          <FormItem>
            <FormLabel>{t('system')}</FormLabel>
            <FormControl>
              <Textarea
                {...field}
                rows={8}
                placeholder={t('messagePlaceholder')}
                className="overflow-y-auto"
              />
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <SimilaritySliderFormField isTooltipShown></SimilaritySliderFormField>
      <TopNFormField></TopNFormField>
      <SwitchFormField
        name={'prompt_config.refine_multiturn'}
        label={t('multiTurn')}
        tooltip={t('multiTurnTip')}
      ></SwitchFormField>
      <UseKnowledgeGraphFormField name="prompt_config.use_kg"></UseKnowledgeGraphFormField>
      <SwitchFormField
        name={'prompt_config.reasoning'}
        label={t('reasoning')}
        tooltip={t('reasoningTip')}
      ></SwitchFormField>
      <RerankFormFields></RerankFormFields>
      <CrossLanguageFormField></CrossLanguageFormField>
      <DynamicVariableForm></DynamicVariableForm>
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-chats/chat/app-settings/chat-prompt-engine.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ChatPromptEngine
**Imports** (10): @/components/cross-language-form-field, @/components/rerank, @/components/similarity-slider, @/components/switch-fom-field, @/components/top-n-item, @/components/ui/textarea, @/components/use-knowledge-graph-item, @/hooks/common-hooks, react-hook-form, ./dynamic-variable

## Detailed Component Breakdown

### Component/Function: `ChatPromptEngine`


## Dependencies & Imports

- `./dynamic-variable`
- `@/components/cross-language-form-field`
- `@/components/rerank`
- `@/components/similarity-slider`
- `@/components/switch-fom-field`
- `@/components/top-n-item`
- `@/components/ui/textarea`
- `@/components/use-knowledge-graph-item`
- `@/hooks/common-hooks`
- `react-hook-form`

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

- Potential test files: `web/src/pages/next-chats/chat/app-settings/chat-prompt-engine.tsx`, `web/src/pages/next-chats/chat/app-settings/chat-prompt-engine.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [chat-prompt-engine.tsx_kw.md](./chat-prompt-engine.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.763438*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
