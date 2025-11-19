# File Documentation: use-export-json.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-export-json.ts`
- **Type**: TypeScript Source Code
- **Size**: 521 bytes (0.51 KB)
- **Lines**: 18
- **Words**: 46
- **Characters**: 521
- **Last Modified**: 2025-11-19T02:13:24.663587
- **Extension**: `.ts`

## Original Source

```typescript
import { useFetchAgent } from '@/hooks/use-agent-request';
import { downloadJsonFile } from '@/utils/file-util';
import { useCallback } from 'react';
import { useBuildDslData } from './use-build-dsl';

export const useHandleExportJsonFile = () => {
  const { buildDslData } = useBuildDslData();
  const { data } = useFetchAgent();

  const handleExportJson = useCallback(() => {
    downloadJsonFile(buildDslData().graph, `${data.title}.json`);
  }, [buildDslData, data.title]);

  return {
    handleExportJson,
  };
};

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-export-json.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useHandleExportJsonFile
**Imports** (4): @/hooks/use-agent-request, @/utils/file-util, react, ./use-build-dsl

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `./use-build-dsl`
- `@/hooks/use-agent-request`
- `@/utils/file-util`
- `react`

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

- Potential test files: `web/src/pages/agent/hooks/use-export-json.ts`, `web/src/pages/agent/hooks/use-export-json.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [use-export-json.ts_kw.md](./use-export-json.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.557370*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
