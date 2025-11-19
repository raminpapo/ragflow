# Documentation: knowledge-graph.tsx

**Path**: `web/src/pages/dataset/dataset-setting/configuration/knowledge-graph.tsx`  
**Lines**: 16  
**Size**: 513 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```tsx
import { DelimiterFormField } from '@/components/delimiter-form-field';
import { EntityTypesFormField } from '@/components/entity-types-form-field';
import { MaxTokenNumberFormField } from '@/components/max-token-number-from-field';

export function KnowledgeGraphConfiguration() {
  return (
    <>
      <>
        <EntityTypesFormField></EntityTypesFormField>
        <MaxTokenNumberFormField max={8192 * 2}></MaxTokenNumberFormField>
        <DelimiterFormField></DelimiterFormField>
      </>
    </>
  );
}

```

## Overview

**Imports** (3 total):
```typescript
import { DelimiterFormField } from '@/components/delimiter-form-field';
import { EntityTypesFormField } from '@/components/entity-types-form-field';
import { MaxTokenNumberFormField } from '@/components/max-token-number-from-field';
```

**Functions/Constants** (1): KnowledgeGraphConfiguration


## Detailed Component Walkthrough

### `KnowledgeGraphConfiguration`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/components/delimiter-form-field, @/components/entity-types-form-field, @/components/max-token-number-from-field

**Related Files in `web/src/pages/dataset/dataset-setting/configuration/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_knowledge-graph.tsx`, `knowledge-graph_test.tsx`