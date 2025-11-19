# File Documentation: interface.ts

## File Metadata
- **Path**: `web/src/pages/user-setting/data-source/interface.ts`
- **Type**: TypeScript Source Code
- **Size**: 945 bytes (0.92 KB)
- **Lines**: 46
- **Words**: 88
- **Characters**: 945
- **Last Modified**: 2025-11-19T02:13:24.814588
- **Extension**: `.ts`

## Original Source

```typescript
import { RunningStatus } from '@/constants/knowledge';
import { DataSourceKey } from './contant';

export interface IDataSorceInfo {
  id: DataSourceKey;
  name: string;
  description: string;
  icon: React.ReactNode;
}

export type IDataSource = IDataSourceBase & {
  config: any;
  indexing_start: null | string;
  input_type: string;
  prune_freq: number;
  refresh_freq: number;
  status: string;
  tenant_id: string;
  update_date: string;
  update_time: number;
};

export interface IDataSourceBase {
  id: string;
  name: string;
  source: DataSourceKey;
}

export interface IDataSourceLog {
  connector_id: string;
  error_count: number;
  error_msg: string;
  id: string;
  kb_id: string;
  kb_name: string;
  name: string;
  new_docs_indexed: number;
  poll_range_end: null | string;
  poll_range_start: null | string;
  reindex: string;
  source: DataSourceKey;
  status: RunningStatus;
  tenant_id: string;
  timeout_secs: number;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/user-setting/data-source/interface.ts`.

## Structure Analysis

**Exports** (4): interface, type, interface, interface
**Imports** (2): @/constants/knowledge, ./contant

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./contant`
- `@/constants/knowledge`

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

- Potential test files: `web/src/pages/user-setting/data-source/interface.ts`, `web/src/pages/user-setting/data-source/interface.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

5 keywords identified. See [interface.ts_kw.md](./interface.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:15.107020*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
