# File Documentation: index.tsx

## File Metadata
- **Path**: `web/src/components/metadata-filter/index.tsx`
- **Type**: TypeScript React Component
- **Size**: 1,978 bytes (1.93 KB)
- **Lines**: 81
- **Words**: 161
- **Characters**: 1,978
- **Last Modified**: 2025-11-19T02:13:24.444584
- **Extension**: `.tsx`

## Original Source

```tsx
import { DatasetMetadata } from '@/constants/chat';
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext, useWatch } from 'react-hook-form';
import { z } from 'zod';
import { SelectWithSearch } from '../originui/select-with-search';
import { RAGFlowFormItem } from '../ragflow-form';
import { MetadataFilterConditions } from './metadata-filter-conditions';

type MetadataFilterProps = {
  prefix?: string;
  canReference?: boolean;
};

export const MetadataFilterSchema = {
  meta_data_filter: z
    .object({
      method: z.string().optional(),
      manual: z
        .array(
          z.object({
            key: z.string(),
            op: z.string(),
            value: z.string(),
          }),
        )
        .optional(),
    })
    .optional(),
};

export function MetadataFilter({
  prefix = '',
  canReference,
}: MetadataFilterProps) {
  const { t } = useTranslate('chat');
  const form = useFormContext();

  const methodName = prefix + 'meta_data_filter.method';

  const kbIds: string[] = useWatch({
    control: form.control,
    name: prefix + 'kb_ids',
  });
  const metadata = useWatch({
    control: form.control,
    name: methodName,
  });
  const hasKnowledge = Array.isArray(kbIds) && kbIds.length > 0;

  const MetadataOptions = Object.values(DatasetMetadata).map((x) => {
    return {
      value: x,
      label: t(`meta.${x}`),
    };
  });

  return (
    <>
      {hasKnowledge && (
        <RAGFlowFormItem
          label={t('metadata')}
          name={methodName}
          tooltip={t('metadataTip')}
        >
          <SelectWithSearch
            options={MetadataOptions}
            triggerClassName="!bg-bg-input"
          />
        </RAGFlowFormItem>
      )}
      {hasKnowledge && metadata === DatasetMetadata.Manual && (
        <MetadataFilterConditions
          kbIds={kbIds}
          prefix={prefix}
          canReference={canReference}
        ></MetadataFilterConditions>
      )}
    </>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/metadata-filter/index.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (2): MetadataFilterSchema, MetadataFilter
**Imports** (7): @/constants/chat, @/hooks/common-hooks, react-hook-form, zod, ../originui/select-with-search, ../ragflow-form, ./metadata-filter-conditions

## Detailed Component Breakdown

### Component/Function: `MetadataFilterSchema`

### Component/Function: `MetadataFilter`

### Component/Function: `MetadataOptions`


## Dependencies & Imports

- `../originui/select-with-search`
- `../ragflow-form`
- `./metadata-filter-conditions`
- `@/constants/chat`
- `@/hooks/common-hooks`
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

- Potential test files: `web/src/components/metadata-filter/index.tsx`, `web/src/components/metadata-filter/index.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

11 keywords identified. See [index.tsx_kw.md](./index.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.314327*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
