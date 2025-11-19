# File Documentation: interface.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset-overview/interface.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,455 bytes (1.42 KB)
- **Lines**: 65
- **Words**: 134
- **Characters**: 1,455
- **Last Modified**: 2025-11-19T02:13:24.727587
- **Extension**: `.ts`

## Original Source

```typescript
import { RunningStatus, RunningStatusMap } from '../dataset/constant';
import { LogTabs } from './dataset-common';

export interface DocumentLog {
  fileName: string;
  status: RunningStatus;
  statusName: typeof RunningStatusMap;
}

export interface FileLogsTableProps {
  data: Array<IFileLogItem & DocumentLog>;
  pageCount: number;
  pagination: {
    current: number;
    pageSize: number;
    total: number;
  };
  setPagination: (pagination: { page: number; pageSize: number }) => void;
  loading?: boolean;
  active: (typeof LogTabs)[keyof typeof LogTabs];
}

export interface IOverviewTotal {
  cancelled: number;
  failed: number;
  finished: number;
  processing: number;
  downloaded: number;
}

export interface IFileLogItem {
  create_date: string;
  create_time: number;
  document_id: string;
  document_name: string;
  document_suffix: string;
  document_type: string;
  dsl: any;
  path: string[];
  task_id: string;
  id: string;
  name: string;
  kb_id: string;
  operation_status: string;
  parser_id: string;
  pipeline_id: string;
  pipeline_title: string;
  avatar: string;
  process_begin_at: null | string;
  process_duration: number;
  progress: number;
  progress_msg: string;
  source_type?: string;
  source_from?: string;
  status: string;
  task_type: string;
  tenant_id: string;
  update_date: string;
  update_time: number;
}
export interface IFileLogList {
  logs: Array<IFileLogItem & DocumentLog>;
  total: number;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset-overview/interface.ts`.

## Structure Analysis

**Exports** (5): interface, interface, interface, interface, interface
**Imports** (2): ../dataset/constant, ./dataset-common

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../dataset/constant`
- `./dataset-common`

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

- Potential test files: `web/src/pages/dataset/dataset-overview/interface.ts`, `web/src/pages/dataset/dataset-overview/interface.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

6 keywords identified. See [interface.ts_kw.md](./interface.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.232335*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
