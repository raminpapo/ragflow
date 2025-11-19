# File Documentation: file-manager.ts

## File Metadata
- **Path**: `web/src/interfaces/database/file-manager.ts`
- **Type**: TypeScript Source Code
- **Size**: 761 bytes (0.74 KB)
- **Lines**: 40
- **Words**: 74
- **Characters**: 761
- **Last Modified**: 2025-11-19T02:13:24.494585
- **Extension**: `.ts`

## Original Source

```typescript
export interface IFile {
  create_date: string;
  create_time: number;
  created_by: string;
  id: string;
  kbs_info: { kb_id: string; kb_name: string }[];
  location: string;
  name: string;
  parent_id: string;
  size: number;
  tenant_id: string;
  type: string;
  update_date: string;
  update_time: number;
  source_type: string;
  has_child_folder?: boolean;
}

export interface IFolder {
  create_date: string;
  create_time: number;
  created_by: string;
  id: string;
  location: string;
  name: string;
  parent_id: string;
  size: number;
  tenant_id: string;
  type: string;
  update_date: string;
  update_time: number;
  source_type: string;
}

export type IFetchFileListResult = {
  files: IFile[];
  parent_folder: IFolder;
  total: number;
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/database/file-manager.ts`.

## Structure Analysis

**Exports** (3): interface, interface, type

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

No dependencies detected.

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

- Potential test files: `web/src/interfaces/database/file-manager.ts`, `web/src/interfaces/database/file-manager.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [file-manager.ts_kw.md](./file-manager.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.957168*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
