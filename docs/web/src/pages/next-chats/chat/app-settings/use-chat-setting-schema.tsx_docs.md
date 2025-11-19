# File Documentation: use-chat-setting-schema.tsx

## File Metadata
- **Path**: `web/src/pages/next-chats/chat/app-settings/use-chat-setting-schema.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,755 bytes (1.71 KB)
- **Lines**: 59
- **Words**: 162
- **Characters**: 1,755
- **Last Modified**: 2025-11-19T02:13:24.781588
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  LlmSettingEnabledSchema,
  LlmSettingFieldSchema,
} from '@/components/llm-setting-items/next';
import { MetadataFilterSchema } from '@/components/metadata-filter';
import { rerankFormSchema } from '@/components/rerank';
import {
  similarityThresholdSchema,
  vectorSimilarityWeightSchema,
} from '@/components/similarity-slider';
import { topnSchema } from '@/components/top-n-item';
import { useTranslate } from '@/hooks/common-hooks';
import { z } from 'zod';

export function useChatSettingSchema() {
  const { t } = useTranslate('chat');

  const promptConfigSchema = z.object({
    quote: z.boolean(),
    keyword: z.boolean(),
    tts: z.boolean(),
    empty_response: z.string().optional(),
    prologue: z.string().optional(),
    system: z.string().min(1, { message: t('systemMessage') }),
    refine_multiturn: z.boolean(),
    use_kg: z.boolean(),
    parameters: z.array(
      z.object({
        key: z.string(),
        optional: z.boolean(),
      }),
    ),
    tavily_api_key: z.string().optional(),
    reasoning: z.boolean().optional(),
    cross_languages: z.array(z.string()).optional(),
    toc_enhance: z.boolean().optional(),
  });

  const formSchema = z.object({
    name: z.string().min(1, { message: t('assistantNameMessage') }),
    icon: z.string(),
    description: z.string().optional(),
    kb_ids: z.array(z.string()).min(0, {
      message: t('knowledgeBasesMessage'),
    }),
    prompt_config: promptConfigSchema,
    ...rerankFormSchema,
    llm_setting: z.object(LlmSettingFieldSchema),
    ...LlmSettingEnabledSchema,
    llm_id: z.string().optional(),
    ...vectorSimilarityWeightSchema,
    ...similarityThresholdSchema,
    ...topnSchema,
    ...MetadataFilterSchema,
  });

  return formSchema;
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-chats/chat/app-settings/use-chat-setting-schema.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useChatSettingSchema
**Imports** (5): @/components/metadata-filter, @/components/rerank, @/components/top-n-item, @/hooks/common-hooks, zod

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/components/metadata-filter`
- `@/components/rerank`
- `@/components/top-n-item`
- `@/hooks/common-hooks`
- `zod`

## Usage Examples

Usage examples would be extracted from:
- Inline code comments
- Test files
- Example sections in documentation
- README references

For specific usage, refer to test files and integration points.

## Performance & Security Considerations

⚠️ **Security**: This file may contain references to sensitive data (passwords, secrets, API keys). Ensure proper handling.

## Related Files

- Potential test files: `web/src/pages/next-chats/chat/app-settings/use-chat-setting-schema.tsx`, `web/src/pages/next-chats/chat/app-settings/use-chat-setting-schema.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [use-chat-setting-schema.tsx_kw.md](./use-chat-setting-schema.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.776618*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
