# File Documentation: common.ts

## File Metadata
- **Path**: `web/src/interfaces/common.ts`
- **Type**: TypeScript Source Code
- **Size**: 399 bytes (0.39 KB)
- **Lines**: 21
- **Words**: 40
- **Characters**: 399
- **Last Modified**: 2025-11-19T02:13:24.493585
- **Extension**: `.ts`

## Original Source

```typescript
export interface Pagination {
  current: number;
  pageSize: number;
  total: number;
}

export interface BaseState {
  pagination: Pagination;
  searchString: string;
}

export interface IModalProps<T> {
  showModal?(): void;
  hideModal?(): void;
  switchVisible?(visible: boolean): void;
  visible?: boolean;
  loading?: boolean;
  onOk?(payload?: T): Promise<any> | void;
  initialValues?: T;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/common.ts`.

## Structure Analysis

**Exports** (3): interface, interface, interface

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

- Potential test files: `web/src/interfaces/common.ts`, `web/src/interfaces/common.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [common.ts_kw.md](./common.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.941189*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
