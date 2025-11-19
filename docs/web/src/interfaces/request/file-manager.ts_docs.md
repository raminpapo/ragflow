# File Documentation: file-manager.ts

## File Metadata
- **Path**: `web/src/interfaces/request/file-manager.ts`
- **Type**: TypeScript Source Code
- **Size**: 291 bytes (0.28 KB)
- **Lines**: 15
- **Words**: 24
- **Characters**: 291
- **Last Modified**: 2025-11-19T02:13:24.498585
- **Extension**: `.ts`

## Original Source

```typescript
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

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/request/file-manager.ts`.

## Structure Analysis

**Exports** (2): interface, interface
**Imports** (1): ./base

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./base`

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

- Potential test files: `web/src/interfaces/request/file-manager.ts`, `web/src/interfaces/request/file-manager.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [file-manager.ts_kw.md](./file-manager.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.995533*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
