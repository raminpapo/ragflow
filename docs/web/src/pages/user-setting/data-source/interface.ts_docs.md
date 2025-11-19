# Documentation: interface.ts

**Path**: `web/src/pages/user-setting/data-source/interface.ts`  
**Lines**: 46  
**Size**: 945 bytes  
**Type**: .ts  

## File Metadata

- **Created/Modified**: 2025-11-19T02:13:26
- **Permissions**: 644

## Original Source Code

```ts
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

## Overview

**Imports** (2 total):
```typescript
import { RunningStatus } from '@/constants/knowledge';
import { DataSourceKey } from './contant';
```

**Interfaces** (3): IDataSorceInfo, IDataSourceBase, IDataSourceLog

**Type Definitions** (1): IDataSource


## Detailed Component Walkthrough

See source code for detailed component information.

## Dependencies and Relationships

**External Dependencies** (1): @/constants/knowledge
**Relative Imports** (1): ./contant

**Related Files in `web/src/pages/user-setting/data-source/`**: See folder index

## Usage Examples

No explicit usage examples found in code. Refer to tests or documentation.

## Performance & Security Considerations

No significant security or performance concerns detected through static analysis.

## Testing

**Test files**: Look for `test_interface.ts`, `interface_test.ts`