# Documentation: use-download-output.ts

**Path**: `web/src/pages/agent/hooks/use-download-output.ts`  
**Lines**: 39  
**Size**: 1029 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { useFetchAgent } from '@/hooks/use-agent-request';
import { ITraceData } from '@/interfaces/database/agent';
import { downloadJsonFile } from '@/utils/file-util';
import { get, isEmpty } from 'lodash';
import { useCallback } from 'react';

export function findEndOutput(list?: ITraceData[]) {
  if (Array.isArray(list)) {
    const trace = list.find((x) => x.component_id === 'END')?.trace;

    const str = get(trace, '0.message');

    try {
      if (!isEmpty(str)) {
        const json = JSON.parse(str);
        return json;
      }
    } catch (error) {}
  }
}

export function isEndOutputEmpty(list?: ITraceData[]) {
  return isEmpty(findEndOutput(list));
}
export function useDownloadOutput(data?: ITraceData[]) {
  const { data: agent } = useFetchAgent();

  const handleDownloadJson = useCallback(() => {
    const output = findEndOutput(data);
    if (!isEndOutputEmpty(data)) {
      downloadJsonFile(output, `${agent.title}.json`);
    }
  }, [agent.title, data]);

  return {
    handleDownloadJson,
  };
}

```

## Overview

**Imports** (5 total):
```typescript
import { useFetchAgent } from '@/hooks/use-agent-request';
import { ITraceData } from '@/interfaces/database/agent';
import { downloadJsonFile } from '@/utils/file-util';
import { get, isEmpty } from 'lodash';
import { useCallback } from 'react';
```

**Functions/Constants** (8): findEndOutput, trace, str, json, isEndOutputEmpty, useDownloadOutput, handleDownloadJson, output


## Detailed Component Walkthrough

### `findEndOutput`
**Type**: Function/Component
**Parameters**: `list?: ITraceData[]`

### `isEndOutputEmpty`
**Type**: Function/Component
**Parameters**: `list?: ITraceData[]`

### `useDownloadOutput`
**Type**: Function/Component
**Parameters**: `data?: ITraceData[]`


## Dependencies and Relationships

**External Dependencies** (5): @/hooks/use-agent-request, @/interfaces/database/agent, @/utils/file-util, lodash, react

**Related Files in `web/src/pages/agent/hooks/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_use-download-output.ts`, `use-download-output_test.ts`