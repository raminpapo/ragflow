# Documentation: plugin-service.ts

**Path**: `web/src/services/plugin-service.ts`  
**Lines**: 19  
**Size**: 356 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';

const {
  llm_tools
} = api;

const methods = {
  getLlmTools: {
    url: llm_tools,
    method: 'get',
  },
} as const;

const pluginService = registerServer<keyof typeof methods>(methods, request);

export default pluginService;

```

## Overview

**Imports** (3 total):
```typescript
import api from '@/utils/api';
import registerServer from '@/utils/register-server';
import request from '@/utils/request';
```

**Functions/Constants** (2): methods, pluginService


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (3): @/utils/api, @/utils/register-server, @/utils/request

**Related Files in `web/src/services/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_plugin-service.ts`, `plugin-service_test.ts`