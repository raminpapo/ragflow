# Documentation: plugin-hooks.tsx

**Path**: `web/src/hooks/plugin-hooks.tsx`  
**Lines**: 18  
**Size**: 442 bytes  
**Type**: .tsx  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```tsx
import { ILLMTools } from '@/interfaces/database/plugin';
import pluginService from '@/services/plugin-service';
import { useQuery } from '@tanstack/react-query';

export const useLlmToolsList = (): ILLMTools => {
  const { data } = useQuery({
    queryKey: ['llmTools'],
    initialData: [],
    queryFn: async () => {
      const { data } = await pluginService.getLlmTools();

      return data?.data ?? [];
    },
  });

  return data;
};

```

## Overview

**Imports** (3 total):
```typescript
import { ILLMTools } from '@/interfaces/database/plugin';
import pluginService from '@/services/plugin-service';
import { useQuery } from '@tanstack/react-query';
```

**Functions/Constants** (1): useLlmToolsList


## Detailed Component Walkthrough

### `useLlmToolsList`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/interfaces/database/plugin, @/services/plugin-service, @tanstack/react-query

**Related Files in `web/src/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_plugin-hooks.tsx`, `plugin-hooks_test.tsx`