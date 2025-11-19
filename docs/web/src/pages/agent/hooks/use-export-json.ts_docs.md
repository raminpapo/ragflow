# Documentation: use-export-json.ts

**Path**: `web/src/pages/agent/hooks/use-export-json.ts`  
**Lines**: 18  
**Size**: 521 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useFetchAgent } from '@/hooks/use-agent-request';
import { downloadJsonFile } from '@/utils/file-util';
import { useCallback } from 'react';
import { useBuildDslData } from './use-build-dsl';

export const useHandleExportJsonFile = () => {
  const { buildDslData } = useBuildDslData();
  const { data } = useFetchAgent();

  const handleExportJson = useCallback(() => {
    downloadJsonFile(buildDslData().graph, `${data.title}.json`);
  }, [buildDslData, data.title]);

  return {
    handleExportJson,
  };
};

```

## Overview

**Imports** (4 total):
```typescript
import { useFetchAgent } from '@/hooks/use-agent-request';
import { downloadJsonFile } from '@/utils/file-util';
import { useCallback } from 'react';
import { useBuildDslData } from './use-build-dsl';
```

**Functions/Constants** (2): useHandleExportJsonFile, handleExportJson


## Detailed Component Walkthrough

### `useHandleExportJsonFile`
**Type**: Function/Component


## Dependencies and Relationships

**External Dependencies** (3): @/hooks/use-agent-request, @/utils/file-util, react
**Relative Imports** (1): ./use-build-dsl

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-export-json.ts`, `use-export-json_test.ts`