# Documentation: use-is-pipeline.ts

**Path**: `web/src/pages/agent/hooks/use-is-pipeline.ts`  
**Lines**: 11  
**Size**: 281 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { AgentCategory, AgentQuery } from '@/constants/agent';
import { useSearchParams } from 'umi';

export function useIsPipeline() {
  const [queryParameters] = useSearchParams();

  return (
    queryParameters.get(AgentQuery.Category) === AgentCategory.DataflowCanvas
  );
}

```

## Overview

**Imports** (2 total):
```typescript
import { AgentCategory, AgentQuery } from '@/constants/agent';
import { useSearchParams } from 'umi';
```

**Functions/Constants** (1): useIsPipeline


## Detailed Component Walkthrough

### `useIsPipeline`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (2): @/constants/agent, umi

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-is-pipeline.ts`, `use-is-pipeline_test.ts`