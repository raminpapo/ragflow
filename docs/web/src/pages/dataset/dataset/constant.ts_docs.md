# File Documentation: constant.ts

## File Metadata
- **Path**: `web/src/pages/dataset/dataset/constant.ts`
- **Type**: TypeScript Source Code
- **Size**: 587 bytes (0.57 KB)
- **Lines**: 24
- **Words**: 56
- **Characters**: 587
- **Last Modified**: 2025-11-19T02:13:24.742588
- **Extension**: `.ts`

## Original Source

```typescript
import { RunningStatus } from '@/constants/knowledge';

export const RunningStatusMap = {
  [RunningStatus.UNSTART]: {
    label: 'UNSTART',
    color: 'rgba(var(--accent-primary))',
  },
  [RunningStatus.RUNNING]: {
    label: 'Parsing',
    color: 'var(--team-member)',
  },
  [RunningStatus.CANCEL]: {
    label: 'CANCEL',
    color: 'rgba(var(--state-warning))',
  },
  [RunningStatus.DONE]: {
    label: 'SUCCESS',
    color: 'rgba(var(--state-success))',
  },
  [RunningStatus.FAIL]: { label: 'FAIL', color: 'rgba(var(--state-error))' },
};

export * from '@/constants/knowledge';

```

## High-Level Overview

This is a TypeScript Source Code located at `web/src/pages/dataset/dataset/constant.ts`.

## Structure Analysis

**Exports** (1): RunningStatusMap
**Imports** (1): @/constants/knowledge

## Detailed Component Breakdown

### Component/Function: `RunningStatusMap`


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

- Potential test files: `web/src/pages/dataset/dataset/constant.ts`, `web/src/pages/dataset/dataset/constant.ts`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [constant.ts_kw.md](./constant.ts_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:14.390422*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
