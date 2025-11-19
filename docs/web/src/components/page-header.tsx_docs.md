# File Documentation: page-header.tsx

## File Metadata
- **Path**: `web/src/components/page-header.tsx`
- **Type**: TypeScript React Component
- **Size**: 239 bytes (0.23 KB)
- **Lines**: 10
- **Words**: 25
- **Characters**: 239
- **Last Modified**: 2025-11-19T02:13:24.452584
- **Extension**: `.tsx`

## Original Source

```tsx
import { PropsWithChildren } from 'react';

export function PageHeader({ children }: PropsWithChildren) {
  return (
    <header className="flex justify-between items-center bg-text-title-invert p-5">
      {children}
    </header>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/components/page-header.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): PageHeader
**Imports** (1): react

## Detailed Component Breakdown

### Component/Function: `PageHeader`


## Dependencies & Imports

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

- Potential test files: `web/src/components/page-header.tsx`, `web/src/components/page-header.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

2 keywords identified. See [page-header.tsx_kw.md](./page-header.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:11.402441*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
