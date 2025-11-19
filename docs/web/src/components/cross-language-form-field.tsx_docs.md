# File Documentation: cross-language-form-field.tsx

## File Metadata
- **Path**: `web/src/components/cross-language-form-field.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,756 bytes (1.71 KB)
- **Lines**: 76
- **Words**: 142
- **Characters**: 1,756
- **Last Modified**: 2025-11-19T02:13:24.400584
- **Extension**: `.tsx`

## Original Source

```tsx
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
} from '@/components/ui/form';
import { MultiSelect } from '@/components/ui/multi-select';
import { cn } from '@/lib/utils';
import { t } from 'i18next';
import { toLower } from 'lodash';
import { useFormContext } from 'react-hook-form';
import { useTranslation } from 'react-i18next';

const Languages = [
  'English',
  'Chinese',
  'Spanish',
  'French',
  'German',
  'Japanese',
  'Korean',
  'Vietnamese',
];

export const crossLanguageOptions = Languages.map((x) => ({
  label: t('language.' + toLower(x)),
  value: x,
}));

type CrossLanguageItemProps = {
  name?: string;
  vertical?: boolean;
  label?: string;
};

export const CrossLanguageFormField = ({
  name = 'prompt_config.cross_languages',
  vertical = true,
  label,
}: CrossLanguageItemProps) => {
  const { t } = useTranslation();
  const form = useFormContext();

  return (
    <FormField
      control={form.control}
      name={name}
      render={({ field }) => (
        <FormItem
          className={cn('flex', {
            'gap-2': vertical,
            'flex-col': vertical,
            'justify-between': !vertical,
            'items-center': !vertical,
          })}
        >
          <FormLabel tooltip={t('chat.crossLanguageTip')}>
            {label || t('chat.crossLanguage')}
          </FormLabel>
          <FormControl>
            <MultiSelect
              options={crossLanguageOptions}
              placeholder={t('fileManager.pleaseSelect')}
              maxCount={100}
              {...field}
              onValueChange={field.onChange}
              defaultValue={field.value}
              modalPopover
            />
          </FormControl>
        </FormItem>
      )}
    />
  );
};

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/cross-language-form-field.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): crossLanguageOptions, CrossLanguageFormField
**Imports** (6): @/components/ui/multi-select, @/lib/utils, i18next, lodash, react-hook-form, react-i18next

## Detailed Component Breakdown

### Component/Function: `Languages`

### Component/Function: `CrossLanguageFormField`


## Dependencies & Imports

- `@/components/ui/multi-select`
- `@/lib/utils`
- `i18next`
- `lodash`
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

- Potential test files: `web/src/components/cross-language-form-field.tsx`, `web/src/components/cross-language-form-field.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

10 keywords identified. See [cross-language-form-field.tsx_kw.md](./cross-language-form-field.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:10.968195*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
