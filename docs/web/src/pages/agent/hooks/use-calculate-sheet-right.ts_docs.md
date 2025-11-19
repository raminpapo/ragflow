# File Documentation: use-calculate-sheet-right.ts

## File Metadata
- **Path**: `web/src/pages/agent/hooks/use-calculate-sheet-right.ts`
- **Type**: TypeScript Source Code
- **Size**: 234 bytes (0.23 KB)
- **Lines**: 9
- **Words**: 26
- **Characters**: 234
- **Last Modified**: 2025-11-19T02:13:24.661587
- **Extension**: `.ts`

## Original Source

```typescript
import { useSize } from 'ahooks';

export function useCalculateSheetRight() {
  const size = useSize(document.querySelector('body'));
  const bodyWidth = size?.width ?? 0;

  return bodyWidth > 1800 ? 'right-[620px]' : `right-1/3`;
}

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/agent/hooks/use-calculate-sheet-right.ts`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): useCalculateSheetRight
**Imports** (1): ahooks

## Detailed Component Breakdown

Detailed breakdown not available for this file type.

## Dependencies & Imports

- `ahooks`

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

- Potential test files: `web/src/pages/agent/hooks/use-calculate-sheet-right.ts`, `web/src/pages/agent/hooks/use-calculate-sheet-right.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

3 keywords identified. See [use-calculate-sheet-right.ts_kw.md](./use-calculate-sheet-right.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:13.531829*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
