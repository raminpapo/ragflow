# File Documentation: general-form.tsx

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-setting/general-form.tsx`
- **Type**: TypeScript React Component
- **Size**: 3,103 bytes (3.03 KB)
- **Lines**: 98
- **Words**: 265
- **Characters**: 3,103
- **Last Modified**: 2025-11-19T02:13:24.737587
- **Extension**: `.tsx`

## Original Source

```tsx
import { AvatarUpload } from '@/components/avatar-upload';
import PageRankFormField from '@/components/page-rank-form-field';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '@/components/ui/form';
import { Input } from '@/components/ui/input';
import { useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';
import { TagItems } from './components/tag-item';
import { EmbeddingModelItem } from './configuration/common-item';
import { PermissionFormField } from './permission-form-field';

export function GeneralForm() {
  const form = useFormContext();
  const { t } = useTranslation();

  return (
    <>
      <FormField
        control={form.control}
        name="name"
        render={({ field }) => (
          <FormItem className="items-center space-y-0">
            <div className="flex">
              <FormLabel className="text-sm whitespace-nowrap w-1/4">
                <span className="text-red-600">*</span>
                {t('common.name')}
              </FormLabel>
              <FormControl className="w-3/4">
                <Input {...field}></Input>
              </FormControl>
            </div>
            <div className="flex pt-1">
              <div className="w-1/4"></div>
              <FormMessage />
            </div>
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name="avatar"
        render={({ field }) => (
          <FormItem className="items-center space-y-0">
            <div className="flex">
              <FormLabel className="text-sm  whitespace-nowrap w-1/4">
                {t('setting.avatar')}
              </FormLabel>
              <FormControl className="w-3/4">
                <AvatarUpload {...field}></AvatarUpload>
              </FormControl>
            </div>
            <div className="flex pt-1">
              <div className="w-1/4"></div>
              <FormMessage />
            </div>
          </FormItem>
        )}
      />
      <FormField
        control={form.control}
        name="description"
        render={({ field }) => {
          // null initialize empty string
          if (typeof field.value === 'object' && !field.value) {
            form.setValue('description', '  ');
          }
          return (
            <FormItem className="items-center space-y-0">
              <div className="flex">
                <FormLabel className="text-sm  whitespace-nowrap w-1/4">
                  {t('flow.description')}
                </FormLabel>
                <FormControl className="w-3/4">
                  <Input {...field}></Input>
                </FormControl>
              </div>
              <div className="flex pt-1">
                <div className="w-1/4"></div>
                <FormMessage />
              </div>
            </FormItem>
          );
        }}
      />
      <PermissionFormField></PermissionFormField>
      <EmbeddingModelItem isEdit={true}></EmbeddingModelItem>
      <PageRankFormField></PageRankFormField>

      <TagItems></TagItems>
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/pages/dataset/dataset-setting/general-form.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): GeneralForm
**Imports** (8): @/components/avatar-upload, @/components/page-rank-form-field, @/components/ui/input, react-hook-form, react-i18next, ./components/tag-item, ./configuration/common-item, ./permission-form-field

## Detailed Component Breakdown

### Component/Function: `GeneralForm`


## Dependencies & Imports

- `./components/tag-item`
- `./configuration/common-item`
- `./permission-form-field`
- `@/components/avatar-upload`
- `@/components/page-rank-form-field`
- `@/components/ui/input`
- `react-hook-form`
- `react-i18next`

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

- Potential test files: `web/src/pages/dataset/dataset-setting/general-form.tsx`, `web/src/pages/dataset/dataset-setting/general-form.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

12 keywords identified. See [general-form.tsx_kw.md](./general-form.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.342189*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
