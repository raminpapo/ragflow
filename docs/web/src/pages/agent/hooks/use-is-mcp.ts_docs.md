# File Documentation: use-is-mcp.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-is-mcp.ts`
- **Type**: TypeScript Source Code
- **Size**: 320 bytes (0.31 KB)
- **Lines**: 12
- **Words**: 30
- **Characters**: 320
- **Last Modified**: 2025-11-19T02:13:24.664587
- **Extension**: `.ts`

## Original Source

```typescript
import { Operator } from '../constant';
import useGraphStore from '../store';

export function useIsMcp(operatorName: Operator) {
  const clickedToolId = useGraphStore((state) => state.clickedToolId);

  return (
    operatorName === Operator.Tool &&
    Object.values(Operator).every((x) => x !== clickedToolId)
  );
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-is-mcp.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useIsMcp
**Imports** (2): ../constant, ../store

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `../constant`
- `../store`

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

- Potential test files: `web/src/pages/agent/hooks/use-is-mcp.ts`, `web/src/pages/agent/hooks/use-is-mcp.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [use-is-mcp.ts_kw.md](./use-is-mcp.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.581128*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
