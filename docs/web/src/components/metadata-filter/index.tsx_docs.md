# Documentation: index.tsx

**Path**: `web/src/components/metadata-filter/index.tsx`  
**Lines**: 81  
**Size**: 1978 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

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

## Overview

**Imports** (7 total):
```typescript
import { DatasetMetadata } from '@/constants/chat';
import { useTranslate } from '@/hooks/common-hooks';
import { useFormContext, useWatch } from 'react-hook-form';
import { z } from 'zod';
import { SelectWithSearch } from '../originui/select-with-search';
import { RAGFlowFormItem } from '../ragflow-form';
import { MetadataFilterConditions } from './metadata-filter-conditions';
```

**Type Definitions** (1): MetadataFilterProps

**Functions/Constants** (8): MetadataFilterSchema, MetadataFilter, form, methodName, kbIds, metadata, hasKnowledge, MetadataOptions


## Detailed Component Walkthrough

### `MetadataFilter`
**Type**: Function/Component
**Parameters**: `{
  prefix = '',
  canReference,
}: MetadataFilterProps`


## Dependencies and Relationships

**External Dependencies** (4): @/constants/chat, @/hooks/common-hooks, react-hook-form, zod
**Relative Imports** (3): ../originui/select-with-search, ../ragflow-form, ./metadata-filter-conditions

**Related Files in `web/src/components/metadata-filter/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_index.tsx`, `index_test.tsx`