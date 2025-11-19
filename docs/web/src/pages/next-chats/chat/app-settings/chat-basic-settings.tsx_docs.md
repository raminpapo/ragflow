# File Documentation: chat-basic-settings.tsx

## File Metadata
- **Path**: `web/src/pages/next-chats/chat/app-settings/chat-basic-settings.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,574 bytes (3.49 KB)
- **Lines**: 120
- **Words**: 257
- **Characters**: 3,574
- **Last Modified**: 2025-11-19T02:13:24.779588
- **Extension**: `.tsx`

## Original Source

```tsx
'use client';

import { AvatarUpload } from '@/components/avatar-upload';
import { KnowledgeBaseFormField } from '@/components/knowledge-base-item';
import { MetadataFilter } from '@/components/metadata-filter';
import { SwitchFormField } from '@/components/switch-fom-field';
import { TavilyFormField } from '@/components/tavily-form-field';
import { TOCEnhanceFormField } from '@/components/toc-enhance-form-field';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext } from 'react-hook-form';

export default function ChatBasicSetting() {
  const { t } = useTranslate('chat');
  const form = useFormContext();

  return (
    <div className="space-y-8">
      <FormField
        control={form.control}
        name={'icon'}
        render={({ field }) => (
          <div className="space-y-6">
            <FormItem className="w-full">
              <FormLabel>{t('assistantAvatar')}</FormLabel>
              <FormControl>
                <AvatarUpload {...field}></AvatarUpload>
              </FormControl>
              <FormMessage />
            </FormItem>
          </div>
        )}
      />
      <FormField
        control={form.control}
        name="name"
        render={({ field }) => (
          <FormItem>
            <FormLabel required>{t('assistantName')}</FormLabel>
            <FormControl>
              <Input {...field}></Input>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name="description"
        render={({ field }) => (
          <FormItem>
            <FormLabel>{t('description')}</FormLabel>
            <FormControl>
              <Textarea {...field}></Textarea>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name={'prompt_config.empty_response'}
        render={({ field }) => (
          <FormItem>
            <FormLabel tooltip={t('emptyResponseTip')}>
              {t('emptyResponse')}
            </FormLabel>
            <FormControl>
              <Textarea {...field}></Textarea>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name={'prompt_config.prologue'}
        render={({ field }) => (
          <FormItem>
            <FormLabel tooltip={t('setAnOpenerTip')}>
              {t('setAnOpener')}
            </FormLabel>
            <FormControl>
              <Textarea {...field}></Textarea>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      <SwitchFormField
        name={'prompt_config.quote'}
        label={t('quote')}
        tooltip={t('quoteTip')}
      ></SwitchFormField>
      <SwitchFormField
        name={'prompt_config.keyword'}
        label={t('keyword')}
        tooltip={t('keywordTip')}
      ></SwitchFormField>
      <SwitchFormField
        name={'prompt_config.tts'}
        label={t('tts')}
        tooltip={t('ttsTip')}
      ></SwitchFormField>
      <TOCEnhanceFormField name="prompt_config.toc_enhance"></TOCEnhanceFormField>
      <TavilyFormField></TavilyFormField>
      <KnowledgeBaseFormField></KnowledgeBaseFormField>
      <MetadataFilter></MetadataFilter>
    </div>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/next-chats/chat/app-settings/chat-basic-settings.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): ChatBasicSetting
**Imports** (10): @/components/avatar-upload, @/components/knowledge-base-item, @/components/metadata-filter, @/components/switch-fom-field, @/components/tavily-form-field, @/components/toc-enhance-form-field, @/components/ui/input, @/components/ui/textarea, @/hooks/common-hooks, react-hook-form

## Detailed Component Breakdown

### Component/Function: `ChatBasicSetting`


## Dependencies & Imports

- `@/components/avatar-upload`
- `@/components/knowledge-base-item`
- `@/components/metadata-filter`
- `@/components/switch-fom-field`
- `@/components/tavily-form-field`
- `@/components/toc-enhance-form-field`
- `@/components/ui/input`
- `@/components/ui/textarea`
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

- Potential test files: `web/src/pages/next-chats/chat/app-settings/chat-basic-settings.tsx`, `web/src/pages/next-chats/chat/app-settings/chat-basic-settings.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [chat-basic-settings.tsx_kw.md](./chat-basic-settings.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.757200*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
