# File Documentation: use-is-pipeline.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-is-pipeline.ts`
- **Type**: TypeScript Source Code
- **Size**: 281 bytes (0.27 KB)
- **Lines**: 11
- **Words**: 23
- **Characters**: 281
- **Last Modified**: 2025-11-19T02:13:24.665587
- **Extension**: `.ts`

## Original Source

```typescript
import { AgentCategory, AgentQuery } from '@/constants/agent';
import { useSearchParams } from 'umi';

export function useIsPipeline() {
  const [queryParameters] = useSearchParams();

  return (
    queryParameters.get(AgentQuery.Category) === AgentCategory.DataflowCanvas
  );
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-is-pipeline.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useIsPipeline
**Imports** (2): @/constants/agent, umi

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `@/constants/agent`
- `umi`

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

- Potential test files: `web/src/pages/agent/hooks/use-is-pipeline.ts`, `web/src/pages/agent/hooks/use-is-pipeline.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

4 keywords identified. See [use-is-pipeline.ts_kw.md](./use-is-pipeline.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.584860*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
