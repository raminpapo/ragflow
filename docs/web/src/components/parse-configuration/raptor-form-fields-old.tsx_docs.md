# File Documentation: raptor-form-fields-old.tsx

## File Metadata
- **Path**: `web/src/components/parse-configuration/raptor-form-fields-old.tsx`
- **Type**: TypeScript React Component
- **Size**: 4,408 bytes (4.30 KB)
- **Lines**: 147
- **Words**: 323
- **Characters**: 4,408
- **Last Modified**: 2025-11-19T02:13:24.454584
- **Extension**: `.tsx`

## Original Source

```tsx
import { DocumentParserType } from '@/constants/knowledge';
import { useTranslate } from '@/hooks/common-hooks';
import random from 'lodash/random';
import { Plus } from 'lucide-react';
import { useCallback } from 'react';
import { useFormContext, useWatch } from 'react-hook-form';
import { SliderInputFormField } from '../slider-input-form-field';
import { Button } from '../ui/button';
import {
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
} from '../ui/form';
import { Input } from '../ui/input';
import { Switch } from '../ui/switch';
import { Textarea } from '../ui/textarea';

export const excludedParseMethods = [
  DocumentParserType.Table,
  DocumentParserType.Resume,
  DocumentParserType.One,
  DocumentParserType.Picture,
  DocumentParserType.KnowledgeGraph,
  DocumentParserType.Qa,
  DocumentParserType.Tag,
];

export const showRaptorParseConfiguration = (
  parserId: DocumentParserType | undefined,
) => {
  return !excludedParseMethods.some((x) => x === parserId);
};

export const excludedTagParseMethods = [
  DocumentParserType.Table,
  DocumentParserType.KnowledgeGraph,
  DocumentParserType.Tag,
];

export const showTagItems = (parserId: DocumentParserType) => {
  return !excludedTagParseMethods.includes(parserId);
};

const UseRaptorField = 'parser_config.raptor.use_raptor';
const RandomSeedField = 'parser_config.raptor.random_seed';

// The three types "table", "resume" and "one" do not display this configuration.

const RaptorFormFields = () => {
  const form = useFormContext();
  const { t } = useTranslate('knowledgeConfiguration');
  const useRaptor = useWatch({ name: UseRaptorField });

  const handleGenerate = useCallback(() => {
    form.setValue(RandomSeedField, random(10000));
  }, [form]);

  return (
    <>
      <FormField
        control={form.control}
        name={UseRaptorField}
        render={({ field }) => (
          <FormItem defaultChecked={false}>
            <FormLabel tooltip={t('useRaptorTip')}>{t('useRaptor')}</FormLabel>
            <FormControl>
              <Switch
                checked={field.value}
                onCheckedChange={field.onChange}
              ></Switch>
            </FormControl>
            <FormMessage />
          </FormItem>
        )}
      />
      {useRaptor && (
        <div className="space-y-3">
          <FormField
            control={form.control}
            name={'parser_config.raptor.prompt'}
            render={({ field }) => (
              <FormItem>
                <FormLabel tooltip={t('promptTip')}>{t('prompt')}</FormLabel>
                <FormControl>
                  <Textarea {...field} rows={8} />
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
          <SliderInputFormField
            name={'parser_config.raptor.max_token'}
            label={t('maxToken')}
            tooltip={t('maxTokenTip')}
            defaultValue={256}
            max={2048}
            min={0}
          ></SliderInputFormField>
          <SliderInputFormField
            name={'parser_config.raptor.threshold'}
            label={t('threshold')}
            tooltip={t('thresholdTip')}
            defaultValue={0.1}
            step={0.01}
            max={1}
            min={0}
          ></SliderInputFormField>
          <SliderInputFormField
            name={'parser_config.raptor.max_cluster'}
            label={t('maxCluster')}
            tooltip={t('maxClusterTip')}
            defaultValue={64}
            max={1024}
            min={1}
          ></SliderInputFormField>
          <FormField
            control={form.control}
            name={'parser_config.raptor.random_seed'}
            render={({ field }) => (
              <FormItem>
                <FormLabel>{t('randomSeed')}</FormLabel>
                <FormControl defaultValue={0}>
                  <div className="flex gap-4">
                    <Input {...field} />
                    <Button
                      size={'sm'}
                      onClick={handleGenerate}
                      type={'button'}
                    >
                      <Plus />
                    </Button>
                  </div>
                </FormControl>
                <FormMessage />
              </FormItem>
            )}
          />
        </div>
      )}
    </>
  );
};

export default RaptorFormFields;

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/parse-configuration/raptor-form-fields-old.tsx`.

Contains 0 class(es) and approximately 3 function(s).

## Structure Analysis

**Exports** (5): excludedParseMethods, showRaptorParseConfiguration, excludedTagParseMethods, showTagItems, RaptorFormFields
**Imports** (11): @/constants/knowledge, @/hooks/common-hooks, lodash/random, lucide-react, react, react-hook-form, ../slider-input-form-field, ../ui/button, ../ui/input, ../ui/switch, ../ui/textarea

## Detailed Component Breakdown

### Component/Function: `UseRaptorField`

### Component/Function: `RandomSeedField`

### Component/Function: `RaptorFormFields`


## Dependencies & Imports

- `../slider-input-form-field`
- `../ui/button`
- `../ui/input`
- `../ui/switch`
- `../ui/textarea`
- `@/constants/knowledge`
- `@/hooks/common-hooks`
- `lodash/random`
- `lucide-react`
- `react-hook-form`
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

- Potential test files: `web/src/components/parse-configuration/raptor-form-fields-old.tsx`, `web/src/components/parse-configuration/raptor-form-fields-old.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

18 keywords identified. See [raptor-form-fields-old.tsx_kw.md](./raptor-form-fields-old.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.421208*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
