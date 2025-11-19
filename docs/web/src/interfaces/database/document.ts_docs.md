# File Documentation: document.ts

## File Metadata
- **Path**: `web/src/interfaces/database/document.ts`
- **Type**: TypeScript Source Code
- **Size**: 1,177 bytes (1.15 KB)
- **Lines**: 59
- **Words**: 108
- **Characters**: 1,177
- **Last Modified**: 2025-11-19T02:13:24.494585
- **Extension**: `.ts`

## Original Source

```typescript
import { RunningStatus } from '@/constants/knowledge';

export interface IDocumentInfo {
  chunk_num: number;
  create_date: string;
  create_time: number;
  created_by: string;
  nickname: string;
  id: string;
  kb_id: string;
  location: string;
  name: string;
  parser_config: IParserConfig;
  parser_id: string;
  pipeline_id: string;
  pipeline_name: string;
  process_begin_at?: string;
  process_duration: number;
  progress: number;
  progress_msg: string;
  run: RunningStatus;
  size: number;
  source_type: string;
  status: string;
  suffix: string;
  thumbnail: string;
  token_num: number;
  type: string;
  update_date: string;
  update_time: number;
  meta_fields?: Record<string, any>;
}

export interface IParserConfig {
  delimiter?: string;
  html4excel?: boolean;
  layout_recognize?: boolean;
  pages: any[];
  raptor?: Raptor;
  graphrag?: GraphRag;
}

interface Raptor {
  use_raptor: boolean;
}

interface GraphRag {
  community?: boolean;
  entity_types?: string[];
  method?: string;
  resolution?: boolean;
  use_graphrag?: boolean;
}

export type IDocumentInfoFilter = {
  run_status: Record<number, number>;
  suffix: Record<string, number>;
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/interfaces/database/document.ts`.

## Structure Analysis

**Exports** (3): interface, interface, type
**Imports** (1): @/constants/knowledge

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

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

- Potential test files: `web/src/interfaces/database/document.ts`, `web/src/interfaces/database/document.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [document.ts_kw.md](./document.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.954006*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
