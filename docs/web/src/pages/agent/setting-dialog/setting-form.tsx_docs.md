# File Documentation: setting-form.tsx

## File Metadata
- **Path**: `web/src/pages/agent/setting-dialog/setting-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,258 bytes (3.18 KB)
- **Lines**: 109
- **Words**: 274
- **Characters**: 3,258
- **Last Modified**: 2025-11-19T02:13:24.674587
- **Extension**: `.tsx`

## Original Source

```tsx
import { z } from 'zod';

import { AvatarUpload } from '@/components/avatar-upload';
import { RAGFlowFormItem } from '@/components/ragflow-form';
import { Form, FormControl, FormItem, FormLabel } from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { RadioGroup, RadioGroupItem } from '@/components/ui/radio-group';
import { Textarea } from '@/components/ui/textarea';
import { useTranslate } from '@/hooks/common-hooks';
import { useFetchAgent } from '@/hooks/use-agent-request';
import { zodResolver } from '@hookform/resolvers/zod';
import { useEffect } from 'react';
import { useForm } from 'react-hook-form';

const formSchema = z.object({
  title: z.string().min(1, {}),
  avatar: z.string().optional().nullable(),
  description: z.string().optional().nullable(),
  permission: z.string(),
});

export type SettingFormSchemaType = z.infer<typeof formSchema>;

export const AgentSettingId = 'agentSettingId';

type SettingFormProps = {
  submit: (values: SettingFormSchemaType) => void;
};

export function SettingForm({ submit }: SettingFormProps) {
  const { t } = useTranslate('flow.settings');
  const { data } = useFetchAgent();

  const form = useForm<SettingFormSchemaType>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      title: '',
      permission: 'me',
    },
  });

  useEffect(() => {
    form.reset({
      title: data?.title,
      description: data?.description,
      avatar: data.avatar,
      permission: data?.permission,
    });
  }, [data, form]);

  return (
    <Form {...form}>
      <form
        onSubmit={form.handleSubmit(submit)}
        className="space-y-8"
        id={AgentSettingId}
      >
        <RAGFlowFormItem name="title" label={t('title')}>
          <Input />
        </RAGFlowFormItem>
        <RAGFlowFormItem name="avatar" label={t('photo')}>
          <AvatarUpload></AvatarUpload>
        </RAGFlowFormItem>
        <RAGFlowFormItem name="description" label={t('description')}>
          <Textarea rows={4} />
        </RAGFlowFormItem>

        <RAGFlowFormItem
          name="permission"
          label={t('permissions')}
          tooltip={t('permissionsTip')}
        >
          {(field) => (
            <RadioGroup
              onValueChange={field.onChange}
              value={field.value}
              className="flex"
            >
              <FormItem className="flex items-center gap-3">
                <FormControl>
                  <RadioGroupItem value="me" id="me" />
                </FormControl>
                <FormLabel
                  className="font-normal !m-0 cursor-pointer"
                  htmlFor="me"
                >
                  {t('me')}
                </FormLabel>
              </FormItem>

              <FormItem className="flex items-center gap-3">
                <FormControl>
                  <RadioGroupItem value="team" id="team" />
                </FormControl>
                <FormLabel
                  className="font-normal !m-0 cursor-pointer"
                  htmlFor="team"
                >
                  {t('team')}
                </FormLabel>
              </FormItem>
            </RadioGroup>
          )}
        </RAGFlowFormItem>
      </form>
    </Form>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/agent/setting-dialog/setting-form.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (3): type, AgentSettingId, SettingForm
**Imports** (12): zod, @/components/avatar-upload, @/components/ragflow-form, @/components/ui/form, @/components/ui/input, @/components/ui/radio-group, @/components/ui/textarea, @/hooks/common-hooks, @/hooks/use-agent-request, @hookform/resolvers/zod, react, react-hook-form

## Detailed Component Breakdown

### Component/Function: `AgentSettingId`

### Component/Function: `SettingForm`


## Dependencies & Imports

- `@/components/avatar-upload`
- `@/components/ragflow-form`
- `@/components/ui/form`
- `@/components/ui/input`
- `@/components/ui/radio-group`
- `@/components/ui/textarea`
- `@/hooks/common-hooks`
- `@/hooks/use-agent-request`
- `@hookform/resolvers/zod`
- `react-hook-form`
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

- Potential test files: `web/src/pages/agent/setting-dialog/setting-form.tsx`, `web/src/pages/agent/setting-dialog/setting-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

13 keywords identified. See [setting-form.tsx_kw.md](./setting-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.704307*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
