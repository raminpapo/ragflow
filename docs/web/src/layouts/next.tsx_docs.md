# File Documentation: next.tsx

## File Metadata
- **Path**: `web/src/layouts/next.tsx`
- **Type**: TypeScript React Component
- **Size**: 218 bytes (0.21 KB)
- **Lines**: 12
- **Words**: 24
- **Characters**: 218
- **Last Modified**: 2025-11-19T02:13:24.504585
- **Extension**: `.tsx`

## Original Source

```tsx
import { Outlet } from 'umi';
import { Header } from './next-header';

export default function NextLayout() {
  return (
    <main className="h-full flex flex-col">
      <Header />
      <Outlet />
    </main>
  );
}

```

## High-Level Overview

This is a TypeScript React Component located at `web/src/layouts/next.tsx`.

Contains 0 class(es) and approximately 1 function(s).

## Structure Analysis

**Exports** (1): NextLayout
**Imports** (2): umi, ./next-header

## Detailed Component Breakdown

### Component/Function: `NextLayout`


## Dependencies & Imports

- `./next-header`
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

- Potential test files: `web/src/layouts/next.tsx`, `web/src/layouts/next.tsx`

## Testing

Test coverage information would be extracted from test files and coverage reports.

## Keywords Extracted

1 keywords identified. See [next.tsx_kw.md](./next.tsx_kw.md) for full keyword index.

---

*Documentation generated on 2025-11-19T02:17:12.045918*
*Commit: 1cb6b7f5dd5ce4380d40967d4683eb35a27fb7bd*
