# Documentation: file-manager.ts

**Path**: `web/src/interfaces/request/file-manager.ts`  
**Lines**: 15  
**Size**: 291 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:25
- **Permissions**: 644

## Original Source Code

```ts
import { IPaginationRequestBody } from './base';

export interface IFileListRequestBody extends IPaginationRequestBody {
  parent_id?: string; // folder id
}

interface BaseRequestBody {
  parentId: string;
}

export interface IConnectRequestBody {
  fileIds: string[];
  kbIds: string[];
}

```

## Overview

**Imports** (1 total):
```typescript
import { IPaginationRequestBody } from './base';
```

**Interfaces** (3): IFileListRequestBody, BaseRequestBody, IConnectRequestBody


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**Relative Imports** (1): ./base

**Related Files in `web/src/interfaces/request/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_file-manager.ts`, `file-manager_test.ts`